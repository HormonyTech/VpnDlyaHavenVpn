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

## Актуальный список локаций (12 серверов, проверены с телефона)

| Локация / Группа | Кол-во | Протоколы / Особенности | Работает AI (Gemini) |
| :--- | :---: | :--- | :---: |
| `[RU/LTE]` Белые списки РФ и LTE/5G | 6 | VLESS XHTTP / gRPC / WS, CIDR (EU, Сербия, США, Франция, Нидерланды, Anycast) | Да (5 из 6 узлов) |
| 🇵🇱 Польша | 2 | VLESS TLS / Reality | Да |
| 🇳🇱 Нидерланды | 1 | VLESS XHTTP TLS | Да |
| 🇬🇧 Великобритания | 1 | VLESS TLS | Да |
| 🇺🇸 США | 1 | VLESS TLS | Да |
| 🇹🇭 Таиланд | 1 | VLESS WS TLS | Да |
| **Всего** | **12** | **Все проверены через `via proxy GET` с телефона** | **11+ узлов** |

## Источники

- Основная база: `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ (Mobile / CIDR): `igareck/vpn-configs-for-russia` (`Vless-Reality-White-Lists-Rus-Mobile.txt`)
- Пометка `⚡` в названии сервера обозначает быстрые протоколы с минимальными задержками (`Hysteria2` и `VLESS Reality TCP / XHTTP`).
