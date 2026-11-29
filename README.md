# Haven VPN Fork

Подписка для клиента **Happ** с подборкой серверов под мобильные белые списки РФ (`LTE/5G`, `CIDR`, `VLESS Reality / XHTTP`) и стабильных европейских локаций с поддержкой ИИ (**Gemini**, ChatGPT и др.).

## Ссылка на подписку

**Зеркало для РФ (работает без VPN, автообновление с GitHub Pages):**
```text
https://hormonytech.github.io/VpnDlyaHavenVpn/HappVPNConfigs.txt
```

**Резервное CDN-зеркало (jsDelivr, работает без VPN):**
```text
https://cdn.jsdelivr.net/gh/HormonyTech/VpnDlyaHavenVpn@main/HappVPNConfigs.txt
```

**Прямая ссылка GitHub Raw:**
```text
https://raw.githubusercontent.com/HormonyTech/VpnDlyaHavenVpn/main/HappVPNConfigs.txt
```

Скопируйте любую из ссылок выше и добавьте её в клиент **Happ** как подписку.

## Актуальный список локаций (13 рабочих серверов)

| Локация / Группа | Кол-во | Протоколы / Особенности | Работает AI (Gemini) |
| :--- | :---: | :--- | :---: |
| `[RU/LTE]` Белые списки РФ и LTE/5G | 7 | VLESS Reality / XHTTP / gRPC, CIDR (EU, Сербия, США, Нидерланды, Anycast) | Да (6 из 7 узлов) |
| 🇫🇷 Франция | 4 | VLESS XHTTP / TLS | Да |
| 🇳🇱 Нидерланды | 1 | VLESS XHTTP TLS | Да |
| 🇹🇭 Таиланд | 1 | VLESS WS TLS | Да |
| **Всего** | **13** | **Все проверены через `via proxy GET`** | **12+ узлов** |

## Источники

- Основная база: `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ (Mobile / CIDR): `igareck/vpn-configs-for-russia` (`Vless-Reality-White-Lists-Rus-Mobile.txt`)
- Пометка `⚡` в названии сервера обозначает быстрые протоколы с минимальными задержками (`Hysteria2` и `VLESS Reality TCP / XHTTP`).
