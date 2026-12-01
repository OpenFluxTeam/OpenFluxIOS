# OpenFlux for iOS

**English** | [Русский](README.ru.md)

OpenFlux for iOS is a free, open-source VPN client. It encrypts the device's
traffic and sends it to a server you run yourself, or to a server whose owner
gave you a profile (an `openflux://` link or a QR code).

- **Support:** open an [issue](https://github.com/OpenFluxTeam/OpenFluxIOS/issues)
  or write to pasckalottiger@yepez-network.cyou.
- **Privacy policy:** [PRIVACY.md](PRIVACY.md).
- **License:** GPL-3.0-or-later, see [LICENSE](LICENSE).

## Everything the app does

This list is complete. The app has no other modes, no settings outside its own
screens, and nothing that turns on by a date, a region, a server reply or a
gesture.

1. **VPN.** A packet tunnel (`NEPacketTunnelProvider`) carries the device's
   traffic, encrypted on the phone with AES-256-GCM, to the server of the chosen
   profile. It is turned on in the app, in Settings → VPN, or with the Control
   Center switch (iOS 18).
2. **Profiles.** A profile describes one server: its address or meeting place,
   its transports and its encryption key. It is added from an `openflux://`
   link, from a QR code (camera or a photo), or typed by hand, and can be shared
   the same way. Keys are kept in the iOS Keychain.
3. **Your own server.** The "Свой сервер" wizard connects to your VPS over SSH
   with the login you type, installs the open-source OpenFlux server there and
   makes its profile. It can later change the server's transports, update it or
   remove it.
4. **A server on web hosting.** The "Без сервера" wizard uploads the open-source
   PHP version of the server to your own PHP hosting over FTP, with the login
   you type.
5. **Routing.** Chosen domains and addresses can go directly, outside the
   tunnel; an optional built-in list does the same for Russian sites.
6. **Checks.** Profile latency, the exit IP and a connection log that stays on
   the device.

## Transports

The tunnel is always encrypted end to end between the phone and your server.
What differs is the path the encrypted packets take:

| Transport | Path |
|---|---|
| Direct | A TCP connection straight to your server's address |
| cups.online | Rooms of the cups.online collaborative editor, created by your server |
| Avito Code | Rooms of the Avito Code collaborative editor, created by your server |
| Yandex Document, Yandex Board | A public document or board you created and opened for editing by link |
| Yandex Telemost | A conference you created, joined by its invitation link |

The relayed transports exist for networks where a direct connection to a server
abroad does not work. The app joins the room, document or conference the same
way a guest with the link does: **it never signs in to any of these services,
has no built-in browser, and does not read, keep or send anyone's account,
password, cookie or session.** The service sees the phone's IP address and
encrypted packets, nothing else. A profile can list several transports; the app
uses the first that works.

These services are not affiliated with OpenFlux and have not endorsed it. Using
them as a transport may be against their terms of use; that is the choice of the
person who sets up the server.

## What the app does not have

- No account, registration or sign-in of any kind.
- No purchases, subscriptions, prices, ads or links to anything paid.
- No analytics, crash reporting or tracking, and no request to any server of
  the developer.
- No code downloaded after installation: the iOS build contains no script
  engine, and the transports are the ones compiled in.
- The transports that need an account of a third-party service (Mail.ru, MAX)
  and the JavaScript transports of the desktop and Android clients are not in
  the iOS build. A profile that carries one says so and uses its other
  transports.

## What the app contacts

- The server of the profile, directly or through the transport listed above.
- A DNS-over-TLS resolver for names that are opened directly (Yandex, Google or
  Cloudflare by default; can be changed in Settings).
- `api.ipify.org`, through the tunnel, to show the exit IP.
- Your VPS over SSH or your hosting over FTP, only while you use a wizard.

## Code

| Path | What |
|---|---|
| `ios-app/` | The Xcode project: the app, the packet tunnel extension, the Control Center switch |
| `iosUi/` | The iOS side of the interface (Kotlin/Native) |
| `shared/` | The interface shared with the desktop and Android clients (submodule, Compose Multiplatform) |
| `core/` | The tunnel itself (submodule, Go) |

`shared/` and `core/` also serve the desktop and Android clients, which have
features the iOS app does not. Those parts are left out of the iOS binary at
compile time: `buildExtras` and `serviceExtras` are `null` in the iOS source set
of `shared/`, and the files built with `//go:build !ios` are not part of the iOS
library of `core/`.

To build the app: `./build_ios_app.sh` (Xcode, JDK 17, Go).
