package io.openflux.ios

import androidx.compose.runtime.remember
import androidx.compose.ui.window.ComposeUIViewController
import io.openflux.app.platform.NoScrollbars
import io.openflux.app.platform.Shortcuts
import io.openflux.app.shell.OpenFluxApp
import io.openflux.desktop.model.CoreShareLinkCodec
import io.openflux.desktop.service.AppContainer
import io.openflux.desktop.service.NodeKeepingConnection
import io.openflux.desktop.service.PhpHostingService
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import platform.UIKit.UIViewController

/**
 * The shared OpenFlux UI for the iOS app. Swift presents this controller; the
 * VPN itself stays in the Swift packet-tunnel extension.
 */
fun MainViewController(): UIViewController {
    val platform = IosPlatformServices()
    // The App Store app is a client for one's own servers: no account of any kind, no sign-in to a third-party
    // service and no built-in browser (AppContainer's defaults; shared's buildExtras is null on iOS).
    // Builds up to 129 could keep a Yandex or Mail.ru session in the Keychain. This build has no sign-in and
    // sends no session anywhere: whatever an old build left is erased at the first start.
    SharedKeychain.set("openflux.accounts", "sessions", "")
    SharedKeychain.set("openflux.accounts", "cookiestore", "")
    val profiles = DefaultsProfiles()
    val settings = DefaultsSettings()
    val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main)
    val codec = CoreShareLinkCodec(IosCoreLinks)
    val phpHosting = PhpHostingService(IosPhpTransport(), clock = platform::now)
    val container = AppContainer(
        profiles = profiles,
        settings = settings,
        // A "без сервера" profile first asks its node on the hosting to run (as on the desktop).
        connection = NodeKeepingConnection(IosConnectionService(profiles, settings), phpHosting, scope),
        platform = platform,
        shareCodec = codec,
        nodeWizard = IosNodeWizard(),
        phpHosting = phpHosting,
    )
    return ComposeUIViewController {
        OpenFluxApp(container, NoScrollbars, remember { Shortcuts() })
    }
}
