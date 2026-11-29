#!/usr/bin/env python3
"""Проверка реального пинга серверов подписки Happ через Xray (via proxy GET)."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
import json
from pathlib import Path
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request

CONFIG_LINE_RE = re.compile(
    r"^(?P<proto>vless|vmess|trojan|hysteria2|hy2|tuic|ss)://(?P<user>[^@]+)@(?P<host>[^:/?#]+):(?P<port>\d+)(?:\?(?P<query>[^#]*))?#(?P<tag>.*)$"
)
DEFAULT_XRAY = Path(__file__).resolve().parent.parent / "xray" / "xray.exe"
DEFAULT_SUB = Path(__file__).with_name("HappVPNConfigs.txt")


@dataclass
class ServerResult:
    index: int
    raw: str
    proto: str
    host: str
    port: int
    tag: str
    status: str
    latency_ms: int | None


def load_lines(source: str) -> list[str]:
    """Загружает строки подписки из локального файла или по HTTP(S)-ссылке."""
    if source.startswith(("http://", "https://")):
        req = urllib.request.Request(source, headers={"User-Agent": "HappPingCheck/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode("utf-8", errors="replace").splitlines()
    return Path(source).read_text(encoding="utf-8").splitlines()


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def build_xray_outbound(user: str, host: str, port: int, params: dict[str, str]) -> dict:
    """Собирает outbound для Xray-core из параметров vless:// ссылки."""
    net = params.get("type", "tcp").lower()
    sec = params.get("security", "none").lower()
    fp = params.get("fp", "chrome")
    sni = params.get("sni") or host

    stream: dict = {"network": net, "security": sec}

    if sec == "reality":
        stream["realitySettings"] = {
            "serverName": sni,
            "fingerprint": fp,
            "publicKey": params.get("pbk", ""),
            "shortId": params.get("sid", ""),
            "spiderX": params.get("spx", "/"),
        }
    elif sec == "tls":
        alpn = [a.strip() for a in params.get("alpn", "").split(",") if a.strip()]
        tls_cfg: dict = {
            "serverName": sni,
            "fingerprint": fp,
            "allowInsecure": params.get("allowInsecure") == "1" or params.get("insecure") == "1",
        }
        if alpn:
            tls_cfg["alpn"] = alpn
        stream["tlsSettings"] = tls_cfg

    if net == "xhttp":
        xhttp_cfg: dict = {
            "path": params.get("path", "/"),
            "mode": params.get("mode", "auto"),
        }
        if params.get("host"):
            xhttp_cfg["host"] = params["host"]
        if params.get("extra"):
            try:
                extra_obj = json.loads(params["extra"])
                if isinstance(extra_obj, dict):
                    # Xray ожидает int для целочисленных полей, даже если в URL записано 100.0
                    for key in ("scMaxBufferedPosts",):
                        if isinstance(extra_obj.get(key), float):
                            extra_obj[key] = int(extra_obj[key])
                    if isinstance(extra_obj.get("xmux"), dict) and isinstance(extra_obj["xmux"].get("maxConnections"), float):
                        extra_obj["xmux"]["maxConnections"] = int(extra_obj["xmux"]["maxConnections"])
                    xhttp_cfg["extra"] = extra_obj
            except json.JSONDecodeError:
                pass
        stream["xhttpSettings"] = xhttp_cfg
    elif net == "grpc":
        stream["grpcSettings"] = {
            "serviceName": params.get("serviceName", ""),
            "multiMode": params.get("mode", "gun") == "multi",
        }
    elif net == "ws":
        ws_cfg: dict = {"path": params.get("path", "/")}
        ws_host = params.get("host") or sni
        if ws_host:
            ws_cfg["headers"] = {"Host": ws_host}
        stream["wsSettings"] = ws_cfg

    user_obj: dict = {"id": user, "encryption": params.get("encryption", "none")}
    if params.get("flow"):
        user_obj["flow"] = params["flow"]

    return {
        "protocol": "vless",
        "settings": {"vnext": [{"address": host, "port": port, "users": [user_obj]}]},
        "streamSettings": stream,
    }


def socks5_http_get(socks_port: int, target_host: str, target_port: int, path: str, timeout: float) -> tuple[int, int]:
    """Выполняет HTTP GET через локальный SOCKS5-прокси и возвращает (status_code, latency_ms)."""
    start = time.perf_counter()
    with socket.create_connection(("127.0.0.1", socks_port), timeout=timeout) as sock:
        sock.settimeout(timeout)
        sock.sendall(b"\x05\x01\x00")
        if sock.recv(2) != b"\x05\x00":
            raise OSError("SOCKS5 auth failed")

        host_bytes = target_host.encode("ascii")
        req = b"\x05\x01\x00\x03" + bytes([len(host_bytes)]) + host_bytes + target_port.to_bytes(2, "big")
        sock.sendall(req)
        resp = sock.recv(10)
        if len(resp) < 2 or resp[1] != 0x00:
            raise OSError(f"SOCKS5 connect error: {resp[1] if len(resp) > 1 else 'eof'}")

        http_req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {target_host}\r\n"
            f"User-Agent: HappPingCheck/1.0\r\n"
            f"Connection: close\r\n\r\n"
        ).encode("ascii")
        sock.sendall(http_req)
        first_line = sock.recv(256).split(b"\r\n", 1)[0].decode("ascii", errors="replace")
        ms = round((time.perf_counter() - start) * 1000)
        parts = first_line.split()
        code = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
        return code, ms


def check_via_proxy(
    index: int, line: str, xray_path: Path, target_url: str, timeout: float
) -> ServerResult | None:
    """Запускает Xray для одного узла и измеряет задержку via proxy GET."""
    match = CONFIG_LINE_RE.match(line.strip())
    if not match:
        return None

    proto = match.group("proto").lower()
    user = match.group("user")
    host = match.group("host")
    port = int(match.group("port"))
    query = match.group("query") or ""
    tag = urllib.parse.unquote(match.group("tag"))

    if proto != "vless":
        return ServerResult(index, line, proto, host, port, tag, f"SKIP ({proto})", None)

    params = {k: v[0] for k, v in urllib.parse.parse_qs(query, keep_blank_values=True).items()}
    parsed_target = urllib.parse.urlparse(target_url)
    target_host = parsed_target.hostname or "cp.cloudflare.com"
    target_port = parsed_target.port or 80
    target_path = parsed_target.path or "/generate_204"

    socks_port = find_free_port()
    config = {
        "log": {"loglevel": "none"},
        "inbounds": [{"listen": "127.0.0.1", "port": socks_port, "protocol": "socks", "settings": {"udp": False}}],
        "outbounds": [build_xray_outbound(user, host, port, params)],
    }

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
        json.dump(config, tmp)
        cfg_path = Path(tmp.name)

    proc = None
    try:
        proc = subprocess.Popen(
            [str(xray_path), "run", "-c", str(cfg_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        # Ждём поднятия локального SOCKS5 порта (до 1.0 сек)
        deadline = time.perf_counter() + 1.0
        while time.perf_counter() < deadline:
            if proc.poll() is not None:
                return ServerResult(index, line, proto, host, port, tag, "FAIL (XrayExit)", None)
            try:
                with socket.create_connection(("127.0.0.1", socks_port), timeout=0.1):
                    break
            except OSError:
                time.sleep(0.02)

        code, ms = socks5_http_get(socks_port, target_host, target_port, target_path, timeout)
        if 200 <= code < 400:
            return ServerResult(index, line, proto, host, port, tag, f"OK ({code})", ms)
        return ServerResult(index, line, proto, host, port, tag, f"FAIL (HTTP {code})", None)
    except Exception as exc:
        return ServerResult(index, line, proto, host, port, tag, f"FAIL ({type(exc).__name__})", None)
    finally:
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=1.0)
            except subprocess.TimeoutExpired:
                proc.kill()
        cfg_path.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка реального пинга серверов подписки Happ (via proxy GET)")
    parser.add_argument(
        "source",
        nargs="?",
        default=str(DEFAULT_SUB),
        help="Путь к файлу или URL подписки (по умолчанию: HappVPNConfigs.txt рядом со скриптом)",
    )
    parser.add_argument("--xray", default=str(DEFAULT_XRAY), help="Путь к xray.exe")
    parser.add_argument("--url", default="http://cp.cloudflare.com/generate_204", help="URL для GET-проверки через прокси")
    parser.add_argument("-t", "--timeout", type=float, default=3.0, help="Таймаут GET в секундах (по умолчанию: 3.0)")
    parser.add_argument("-w", "--workers", type=int, default=24, help="Количество потоков (по умолчанию: 24)")
    args = parser.parse_args()

    xray_path = Path(args.xray)
    if not xray_path.is_file():
        print(f"Не найден xray.exe: {xray_path}", file=sys.stderr)
        return 1

    lines = load_lines(args.source)
    config_lines = [line for line in lines if CONFIG_LINE_RE.match(line.strip())]
    if not config_lines:
        print("Серверы не найдены.", file=sys.stderr)
        return 1

    results: list[ServerResult] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [
            pool.submit(check_via_proxy, i + 1, line, xray_path, args.url, args.timeout)
            for i, line in enumerate(config_lines)
        ]
        for fut in as_completed(futures):
            res = fut.result()
            if res is not None:
                results.append(res)

    results.sort(key=lambda r: (r.latency_ms is None, r.latency_ms or 999999, r.index))

    ok_count = sum(1 for r in results if r.latency_ms is not None)
    fail_count = sum(1 for r in results if r.status.startswith("FAIL"))

    for r in results:
        ping_str = f"{r.latency_ms} ms" if r.latency_ms is not None else r.status
        print(f"#{r.index:02d} | {ping_str:<18} | {r.host}:{r.port} | {r.tag}")

    print("-" * 70)
    print(f"Всего: {len(results)} | OK (via proxy GET): {ok_count} | FAIL: {fail_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
