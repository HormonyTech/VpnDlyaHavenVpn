# Haven VPN Fork

Подписка для клиента **Happ** с подборкой серверов под мобильные белые списки РФ (`LTE/5G`, `CIDR`, `VLESS Reality / XHTTP`) и стабильных европейских локаций с поддержкой ИИ (**Gemini**, ChatGPT и др.).

## Ссылка на подписку (Raw)

```text
https://raw.githubusercontent.com/HormonyTech/VpnDlyaHavenVpn/main/HappVPNConfigs.txt
```

Скопируйте ссылку выше и добавьте её в клиент **Happ** как подписку.

## Актуальный список локаций (16 серверов)

| Локация / Группа | Кол-во | Протоколы / Особенности | Работает AI (Gemini) |
| :--- | :---: | :--- | :---: |
| `[RU/LTE]` Проверенные РФ / Белые списки | 3 | VLESS Reality / XHTTP / gRPC, CIDR | Да (Нидерланды) |
| 🇳🇱 Нидерланды | 1 | VLESS XHTTP TLS | Да |
| `⚡ [RU/LTE]` Anycast CDN (21–40 ms) | 12 | VLESS TLS / Anycast (SE / FI / US / CA) | Да |
| **Всего** | **16** | **Отобраны и пропингованы с GitHub** | **15+ узлов** |

## Источники

- Основная база: `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ и мобильные Anycast-узлы: `igareck/vpn-configs-for-russia` (`Vless-Reality-White-Lists-Rus-Mobile.txt`, `BLACK_VLESS_RUS_mobile.txt`)
- Пометка `⚡` в названии сервера обозначает быстрые протоколы с минимальными задержками (`Hysteria2` и `VLESS Reality TCP / XHTTP`).
