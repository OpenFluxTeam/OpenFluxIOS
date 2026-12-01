#!/usr/bin/env python3
"""Checks an iOS build of OpenFlux for what must not be in it.

    python3 ios-app/appstore/scan_binary.py <file> [<file> ...]

Give it the app's binaries: OpenFlux.app/OpenFlux and
OpenFlux.app/PlugIns/OpenFluxTunnel.appex/OpenFluxTunnel (or the framework and
the core library they are linked from). It looks for each word as UTF-8 and as
UTF-16LE (Kotlin/Native keeps string literals in UTF-16) and exits with 1 when
any is found.

The lists are what the App Store build has no code for (see README.md): a paid
service, an account, a sign-in to a third-party service or its session, a
built-in browser, loadable code, a hidden mode.
"""
import sys

FORBIDDEN = {
    "paid service": [
        "Подписк", "подписк", "Оплат", "оплат", "Купить", "Продлить", "тариф",
        "openflux_bot", "api.openflux.dev", "link.openflux.dev", "t.me/openflux",
        "purchasesInApp", "serviceInApp", "accountSignInInApp", "selfUpdates",
    ],
    "third-party sign-in and sessions": [
        "Войти в ", "Вход в ", "Войти заново", "Передать вход", "вход передан",
        "вашу сессию", "куки входа", "account.mail.ru", "auth.mail.ru", "web.max.ru",
        "OfferExitCookies", "exitcookies", "SetCookieStore", "SetInitialCookies",
        "CaptchaCookies", "pushAccountToExit", "NodePushSignIn",
        "AccountBrowser", "AccountSession(", "AccountKind", "WKWebView",
    ],
    "transports that are not in the iOS build": [
        "OpenFlux/transport/mailru", "OpenFlux/transport/oneme", "OpenFlux/transport/script", "dop251/goja",
    ],
    "loadable code and hidden modes": [
        "Экспериментальн", "Режим разработчика", "developerModeInApp", "scriptsInApp",
        "officialScriptKey",
    ],
}


def main(paths):
    bad = 0
    for path in paths:
        data = open(path, "rb").read()
        for group, words in FORBIDDEN.items():
            for w in words:
                n = data.count(w.encode("utf-8")) + data.count(w.encode("utf-16-le"))
                if n:
                    bad += 1
                    print(f"{path}: {w!r} x{n}  [{group}]")
    print("clean" if not bad else f"{bad} finding(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
