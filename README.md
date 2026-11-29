# Haven VPN Fork

Подписка для клиента **Happ** с подборкой серверов, проверенных реальным `via proxy GET` прямо с мобильной сети Android (`LTE/5G`). Подходит для обхода ограничений и работы с ИИ-сервисами (**Gemini**, ChatGPT, Claude и др.).

---

## Ссылки на подписку

**1. Основная ссылка для РФ (GitHub Pages — работает без VPN, автообновление):**
```text
https://hormonytech.github.io/VpnDlyaHavenVpn/HappVPNConfigs.txt
```

**2. Резервное CDN-зеркало (jsDelivr — работает без VPN):**
```text
https://cdn.jsdelivr.net/gh/HormonyTech/VpnDlyaHavenVpn@main/HappVPNConfigs.txt
```

**3. Прямая ссылка GitHub Raw (может требовать VPN в РФ):**
```text
https://raw.githubusercontent.com/HormonyTech/VpnDlyaHavenVpn/main/HappVPNConfigs.txt
```

Скопируйте первую ссылку и добавьте её в клиент **Happ** как подписку.

---

## Обозначения и значки серверов

| Значок / Тег | Что означает |
| :--- | :--- |
| **`⚡`** | **Быстрый узел** — минимальный пинг и высокая скорость (проверено на мобильной сети, ~280–400 ms `via proxy GET`). |
| **`[RU/LTE]`** | **Мобильный обход (белые списки РФ)** — серверы с маскировкой под разрешённые SNI/CDN (`Apple`, `TikTok`, `Google`, `CIDR`), оптимизированные под LTE/5G. |
| **`[AI]`** | **Поддержка ИИ** — через этот узел работают Gemini, ChatGPT, Claude и другие зарубежные нейросети. |
| **`🌐 Anycast`** | **Маршрутизация через глобальный CDN** — автоматически выбирает ближайший узел. |
| **`gRPC` / `Reality`** | Современные транспорты обхода DPI, устойчивые к блокировкам на мобильных операторах. |

---

## Актуальный список локаций (18 проверенных серверов)

| Локация / Группа | Кол-во | Особенности | Поддержка AI |
| :--- | :---: | :--- | :---: |
| `⚡` Быстрые серверы | 8 | Нидерланды x2, Польша x2, Великобритания, Финляндия, Германия, Франция | Да |
| `[AI]` Стабильные и Азия | 4 | США, Польша, Таиланд, Сингапур | Да |
| `[RU/LTE]` Мобильный обход | 6 | Универсальный EU, Сербия gRPC, США Reality, Anycast TikTok, Франция Apple SNI, Нидерланды | Да (5 из 6 узлов) |
| **Всего** | **18** | **100% проверены через `via proxy GET` с телефона** | **17+ узлов** |

---

## Автоматическая проверка пинга (`ping_check.py`)

В репозитории есть скрипт `ping_check.py`, который проверяет реальную работоспособность каждого VLESS-сервера через `Xray-core` (`via proxy GET` на `cp.cloudflare.com/generate_204`):

- **С ПК:** `python ping_check.py` (с замером скорости: `python ping_check.py --speed`)
- **Прямо с Android-телефона по ADB:** `python ping_check.py --adb --speed`

## Источники

- **Прямая связь / поддержка:** Telegram [`@winsfuck`](https://t.me/winsfuck)
- **Основная база:** `HormonyTech/VpnDlyaHavenVpn`
- Белые списки РФ и мобильные узлы: `igareck/vpn-configs-for-russia`, `Andrejewild/vless-free-keys-russia`, `flaafix/AetrisVPN`
