# Haven VPN Fork

Подписка для клиента **Happ** с подборкой серверов под мобильные белые списки РФ (`LTE/5G`, `CIDR`, `VLESS Reality / XHTTP`) и стабильных европейских локаций с поддержкой ИИ (**Gemini**, ChatGPT и др.).

## Ссылка на подписку (Raw)

```text
https://raw.githubusercontent.com/HormonyTech/VpnDlyaHavenVpn/main/HappVPNConfigs.txt
```

Скопируйте ссылку выше и добавьте её в клиент **Happ** как подписку.

## Актуальный список локаций (37 серверов)

| Локация / Группа | Кол-во | Протоколы / Особенности | Работает AI (Gemini) |
| :--- | :---: | :--- | :---: |
| `[RU/LTE]` Белые списки РФ и LTE/5G | 12 | VLESS Reality / XHTTP / gRPC / WS, CIDR | Частично (зарубежные узлы) |
| 🇷🇺 Россия | 2 | VLESS gRPC TLS | Нет |
| 🇩🇪 Германия | 7 | VLESS Reality / XHTTP TLS | Да |
| 🇳🇱 Нидерланды | 5 | VLESS XHTTP / gRPC TLS | Да |
| 🇫🇷 Франция | 4 | VLESS XHTTP / TLS | Да |
| 🇱🇻 Латвия | 2 | VLESS Reality TCP | Да |
| 🇵🇱 Польша | 1 | VLESS Reality TCP | Да |
| 🇫🇮 Финляндия | 1 | Hysteria2 | Да |
| 🇪🇪 Эстония | 1 | VLESS Reality TCP | Да |
| 🇮🇹 Италия | 1 | VLESS Reality TCP | Да |
| 🇹🇷 Турция | 1 | VLESS Reality TCP | Да |
| **Всего** | **37** | **Без дубликатов по `host:port`** | **34+ узлов** |

## Источники

- Основная база: `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ (Mobile / CIDR): `igareck/vpn-configs-for-russia` (`Vless-Reality-White-Lists-Rus-Mobile.txt`)
- Пометка `⚡` в названии сервера обозначает быстрые протоколы с минимальными задержками (`Hysteria2` и `VLESS Reality TCP / XHTTP`).
