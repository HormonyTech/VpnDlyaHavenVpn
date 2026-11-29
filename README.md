# Haven VPN Fork

Подписка для клиента **Happ** с подборкой серверов под мобильные белые списки РФ (`LTE/5G`, `CIDR`, `VLESS Reality / XHTTP`) и стабильных европейских локаций с поддержкой ИИ (**Gemini**, ChatGPT и др.).

## Ссылка на подписку (Raw)

```text
https://raw.githubusercontent.com/HormonyTech/VpnDlyaHavenVpn/main/HappVPNConfigs.txt
```

Скопируйте ссылку выше и добавьте её в клиент **Happ** как подписку.

## Актуальный список локаций (11 рабочих серверов)

| Локация / Группа | Кол-во | Протоколы / Особенности | Работает AI (Gemini) |
| :--- | :---: | :--- | :---: |
| `[RU/LTE]` Белые списки РФ и LTE/5G | 6 | VLESS Reality / XHTTP / gRPC, CIDR (EU, Сербия, США, Нидерланды) | Да (5 из 6 узлов) |
| 🇫🇷 Франция | 4 | VLESS XHTTP / TLS | Да |
| 🇳🇱 Нидерланды | 1 | VLESS XHTTP TLS | Да |
| **Всего** | **11** | **Все проверены через `via proxy GET`** | **10+ узлов** |

## Источники

- Основная база: `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ (Mobile / CIDR): `igareck/vpn-configs-for-russia` (`Vless-Reality-White-Lists-Rus-Mobile.txt`)
- Пометка `⚡` в названии сервера обозначает быстрые протоколы с минимальными задержками (`Hysteria2` и `VLESS Reality TCP / XHTTP`).
