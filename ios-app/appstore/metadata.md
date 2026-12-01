# App Store metadata — OpenFlux

Карточка приложения. Ограничения App Store Connect указаны в скобках.

Правило для всех текстов: в описании и в заметках для ревьюера названо всё, что
приложение делает, включая сторонние сервисы, через которые может идти туннель
(правила 2.3.1 и 2.5.19: функция, о которой не сказано, считается скрытой). Слов
про «обход блокировок» нет: приложение описывается тем, что оно делает технически.

## Общее

| Поле | Значение |
|---|---|
| Name (30) | `OpenFlux` · запасные: `OpenFlux Tunnel`, `OpenFlux VPN` |
| Primary category | Utilities |
| Secondary category | Productivity |
| Price | Free |
| Support URL | `https://github.com/OpenFluxTeam/OpenFluxIOS` (публичный репозиторий; не бот и не чат) |
| Privacy Policy URL | `https://github.com/OpenFluxTeam/OpenFluxIOS/blob/main/PRIVACY.md` ([PRIVACY.md](../../PRIVACY.md) в корне репозитория) |
| Copyright | `2026 <юридическое название организации>` |
| Age rating | По анкете; «Unrestricted Web Access» теперь «No»: встроенного браузера в приложении нет (с билда 130) |

## Русский (ru)

**Subtitle (30):** `Защищённый туннель к серверу`

**Promotional Text (170):**
Подключайтесь к своему серверу через зашифрованный туннель. Профиль добавляется
ссылкой или QR-кодом, VPN включается одной кнопкой или из Пункта управления.

**Description (4000):**
OpenFlux — бесплатный клиент зашифрованного туннеля (VPN) с открытым исходным
кодом. Трафик устройства шифруется на телефоне и идёт на ваш сервер, а не
напрямую.

Возможности:
• Системный VPN на базе Network Extension: включается в приложении, в
  Настройках → VPN или переключателем в Пункте управления (iOS 18).
• Добавление профиля ссылкой openflux:// или QR-кодом, с камеры или из фото.
• Мастер «Свой сервер»: установка открытого сервера OpenFlux на ваш VPS по SSH
  прямо с телефона. Мастер «Без сервера»: то же на ваш PHP-хостинг по FTP.
• Сквозное шифрование AES-256-GCM между телефоном и вашим сервером.
• Маршрутизация: выбранные домены и адреса можно пустить напрямую, мимо туннеля.
• Проверка задержки профилей и IP выхода, журнал подключения на устройстве.

Транспорты. Зашифрованные пакеты могут идти на сервер прямым TCP-соединением
(Direct) или через сервис совместной работы, если так настроен сервер: комнаты
cups.online и Avito Code, публичный документ или доску Яндекса, конференцию
Яндекс Телемоста. Приложение подключается к ним как гость по ссылке: оно не
входит ни в какие аккаунты и не хранит и не передаёт пароли, куки и сессии.
Эти сервисы не связаны с OpenFlux; использование их как транспорта может
противоречить их условиям.

В приложении нет аккаунта, покупок, подписок, рекламы и аналитики. К серверам
разработчика оно не обращается.

Нужен собственный сервер или профиль от владельца сервера.

**Keywords (100, через запятую без пробелов):**
`vpn,туннель,прокси,socks5,шифрование,сервер,vps,приватность,сеть,безопасность`

## English (en-US)

**Subtitle (30):** `Secure tunnel to your server`

**Promotional Text (170):**
Connect to your own server over an encrypted tunnel. Add a profile by link or QR
code and turn the VPN on with one tap or from Control Center.

**Description (4000):**
OpenFlux is a free, open-source client for an encrypted tunnel (VPN). Your
device's traffic is encrypted on the phone and goes to your own server instead
of directly.

Features:
• System VPN built on Network Extension: turn it on in the app, in Settings → VPN,
  or with the Control Center switch (iOS 18).
• Add a profile with an openflux:// link or a QR code, from the camera or a photo.
• "Your own server" wizard: install the open-source OpenFlux server on your VPS
  over SSH from the phone. "No server" wizard: the same on your PHP hosting over FTP.
• End-to-end AES-256-GCM encryption between the phone and your server.
• Routing: send chosen domains and addresses directly, outside the tunnel.
• Profile latency and exit IP checks, and a connection log kept on the device.

Transports. The encrypted packets can reach the server over a direct TCP
connection (Direct) or, if the server is set up that way, through a
collaboration service: cups.online and Avito Code rooms, a public Yandex
document or board, a Yandex Telemost conference. The app joins them as a guest
with the link: it does not sign in to any account and does not keep or send
passwords, cookies or sessions. These services are not affiliated with
OpenFlux; using them as a transport may be against their terms.

The app has no account, purchases, subscriptions, ads or analytics, and does not
contact any server of the developer.

Requires your own server or a profile from a server's owner.

**Keywords (100):**
`vpn,tunnel,proxy,socks5,encryption,server,vps,privacy,network,security,self-hosted`

## App Review Information

| Поле | Значение |
|---|---|
| Sign-in required | No (в приложении нет аккаунта и входа куда-либо) |
| Contact | имя, телефон, почта ответственного (заполнить) |
| Demo profiles | две ссылки `openflux://…` на тестовый узел, который работает во время ревью: (1) Direct, (2) через cups.online. В репозиторий не кладём |

Заметки ниже — для билда 130. Правило: в них перечислено ВСЁ, что делает
приложение, и каждое утверждение проверено по коду и по бинарнику
(`scan_binary.py`). Перед отправкой нового билда перечитать и сверить заново.

**Notes (English, поле Notes; текст для билда 130):**

```
OpenFlux is a free, open-source VPN client (NEPacketTunnelProvider, com.pnonetwork.openflux.tunnel). Source of this exact build: https://github.com/OpenFluxTeam/OpenFluxIOS. This note lists everything the app does. There are no other modes, no remote switches, and nothing that depends on date, region, language or a server reply.

WHAT CHANGED IN BUILD 130 (after the 5.6 rejection of build 129)
Build 129 still had functionality that our earlier notes did not describe well and that the demo profile did not show. We removed it instead of explaining it:
- Removed: sign-in to Yandex and Mail.ru in an in-app browser (Settings → Сервисы), the storage of that session, and sending it to the user's server ("Передать вход ноде"). Build 130 has no in-app browser (no WKWebView), signs in to nothing, and does not read, store or send any cookie, session, password or token of any third-party service. Sessions saved by older builds are erased at first launch.
- Removed: the Mail.ru and MAX transports (they work only with a user's account) from both the app and the tunnel library.
- Removed: unused code left from the first interface of the app, and the platform switches for features that exist only in our desktop/Android clients. That code is not compiled into the iOS binary.
- Removed: third-party logos, and the Telegram/WhatsApp buttons in "Share" (it now opens the system share sheet).

EVERY FEATURE, AND WHERE TO FIND IT
1. VPN. Home screen, the power button. Encrypts all device traffic (AES-256-GCM) and sends it to the server of the selected profile.
2. Profiles. "+" → "Ссылка или файл" (paste a link), "+" → scan a QR code, or "+" → "Вручную" (type the server by hand). A profile is a server description (address, transports, encryption key), like a WireGuard configuration.
3. "+" → "Свой сервер": a wizard that connects over SSH to the user's own VPS (the user types the address and login), installs the open-source OpenFlux server there and creates the profile. The same screen later updates or removes that server.
4. "+" → "Без сервера (хостинг)": the same for the user's own PHP web hosting, over FTP.
5. Settings → routing: domains and addresses that go outside the tunnel.
6. Latency check, exit IP, a connection log that stays on the device.
7. Control Center switch (iOS 18) that turns the same VPN on and off.

TRANSPORTS (how the encrypted packets reach the user's server)
- Direct: a TCP connection to the server's address.
- Relayed through a third-party collaboration service, when the server's owner set it up that way: cups.online rooms, Avito Code rooms, a public Yandex document or board, a Yandex Telemost conference. The app joins the room/document/conference as an anonymous guest with the link, exactly as a browser without an account would, and exchanges encrypted packets with the server through it. No account of these services is used. The service sees the device's IP address and encrypted data only. Purpose: the server stays reachable from networks where a direct connection to it does not work.
- We are not affiliated with these services and have no agreement with them. If this use is not acceptable under guideline 5.2.2, please tell us and we will remove the relayed transports and leave Direct only.

HOW TO TEST
Profile A (Direct):
openflux://v1/<DEMO A: в App Store Connect, в репозиторий не кладём>
Profile B (the same server through cups.online, so that a relayed transport can be seen working):
openflux://v1/<DEMO B: в App Store Connect, в репозиторий не кладём>
1. Tap "+" → "Ссылка или файл", paste a link, tap "Добавить профиль".
2. Tap the power button and allow the VPN configuration.
3. Home shows "Подключено"; under "Сведения" the external IP is our test server (d1.aurorix.net, 89.35.130.1) and "Сейчас через" shows the transport in use.
No sign-in, account or code is needed for any feature. The app is iPhone-only and runs on iPad in compatibility mode.

BUSINESS MODEL
Free. No accounts, subscriptions, purchases, prices, ads or payment links; nothing to unlock. The app does not issue, sell or validate profiles and contacts no server of ours. Users get a profile by installing the open-source server on their own VPS/hosting with the wizards above, or from whoever runs a server.
For transparency: outside the App Store our team tested a paid hosted service (a Telegram bot, for desktop and Android clients). It is being moved to a separate product with its own name, app and website. This iOS app has no integration with it and never mentions it.

VPN DATA
1. Collected using VPN: none. The developer does not receive, log, inspect or store tunneled traffic. No analytics or crash-reporting SDK.
2. What the app contacts: the server of the profile (directly or through the transport above); a DNS-over-TLS resolver (Yandex, Google or Cloudflare by default, configurable); api.ipify.org through the tunnel to show the exit IP; the user's own VPS over SSH / hosting over FTP while a wizard is used. Nothing else.
3. Third parties: no user data is sold or shared. Profiles and keys stay on the device (keys in the Keychain). Privacy policy: https://github.com/OpenFluxTeam/OpenFluxIOS/blob/main/PRIVACY.md

Encryption: standard algorithms only (AES-GCM, HMAC-SHA256, scrypt); not distributed in France.
ATS: NSAllowsArbitraryLoads is set because users enter addresses of their own servers and hosting (plain HTTP).
Camera: only to scan profile QR codes.
Tested on: <заполнить: модели iPhone и версии iOS, на которых проверен именно этот билд>
```

**Ответ в App Review (Resolution Center), вместе с билдом 130:**

```
Hello,

Thank you for the review. We re-read all our correspondence, the guidelines and the whole code base of the app, and we understand why build 129 was rejected again under 5.6. We want to state plainly what was wrong on our side.

1. Build 129 contained functionality that our notes did not describe with specificity and that the demo profile did not show:
   - Settings → "Сервисы": signing in to Yandex or Mail.ru in an in-app browser, keeping that session on the device and, after a consent dialog, sending it to the user's own server ("Передать вход ноде").
   - Transports that carry the encrypted tunnel through third-party collaboration services (Yandex documents/boards/Telemost, Mail.ru documents, MAX calls, cups.online and Avito Code rooms). Our demo profile used only the Direct transport, and the App Store description did not name these services.
2. Our earlier replies were incomplete or inconsistent: in the first one we wrote that the app had no other modes while a non-working "subscription key" field was still present, and in the VPN answer we named a host (api.openflux.dev) that the iOS app does not contact. These were our mistakes, not an attempt to mislead; we are sorry for them.

What we did in build 130:
   - Removed the in-app browser, every sign-in to a third-party service, the storage of such sessions and their transfer anywhere. Sessions saved by older builds are erased at first launch.
   - Removed the transports that need a user's account (Mail.ru, MAX) from the app and from the tunnel library.
   - Removed leftover code of the old interface and the build switches for features of our desktop/Android clients; that code is not compiled into the iOS binary.
   - Rewrote the App Store description, the review notes, the privacy policy and the public README so that each of them lists everything the app does, including the relayed transports and the names of the services. Two demo profiles are provided: Direct and one through cups.online.

What remains and we want you to see: the relayed transports through cups.online, Avito Code and public Yandex documents/boards/Telemost, joined as an anonymous guest with no account. We are not affiliated with these services. If they are not acceptable, tell us and we will remove them and leave only the direct connection.

If anything else in the app looks undocumented to you, please name it and we will explain or remove it. We would also be glad to discuss this by phone.

Best regards,
P. N. O. NETWORK EOOD
```

## Скриншоты (6.9″, портрет)

Что показать, по порядку:
1. Главный экран: подключено, IP выхода, трафик.
2. Список профилей с задержками.
3. Добавление профиля: QR или ссылка.
4. Мастер «Свой сервер».
5. Маршрутизация (прямые домены).
6. Пункт управления с переключателем OpenFlux (iOS 18).

На скриншотах не должно быть реальных адресов, токенов, почты и чужих
логотипов: это 5.2. В самом приложении чужих логотипов нет (с билда 130).
