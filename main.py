"""PROJECT NEXUS — Created by Pragadeesh."""
import sys
if hasattr(sys, 'set_lazy_imports_filter'):
    sys.set_lazy_imports_filter(lambda *args: False)
import threading, os, getpass
try:
    from werkzeug.serving import make_server
    from PySide6.QtWidgets import QApplication, QMainWindow
    from PySide6.QtWebEngineWidgets import QWebEngineView
    from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineSettings, QWebEngineScript
    from PySide6.QtCore import QUrl, Qt, QObject, Slot, QFile, QIODevice
    from PySide6.QtWebChannel import QWebChannel
    from PySide6.QtGui import QShortcut, QKeySequence, QDesktopServices
    import server, database
except ImportError as error:
    print('\nA required component is missing:', error)
    print('Run INSTALL_WINDOWS.bat from the extracted project folder, then try again.')
    sys.exit(1)

class ExternalPage(QWebEnginePage):
    def createWindow(self, window_type):
        page = QWebEnginePage(self)
        def open_external(url):
            if url.isValid() and url.scheme() in ('http', 'https'):
                page.urlChanged.disconnect(open_external)
                QDesktopServices.openUrl(url)
                page.deleteLater()
        page.urlChanged.connect(open_external)
        return page

class DesktopBridge(QObject):
    def __init__(self, window):
        super().__init__(window)
        self.window = window

    @Slot()
    def toggleFullscreen(self):
        self.window.toggle_full()

class MainWindow(QMainWindow):
    def __init__(self, port):
        super().__init__()
        self.setWindowTitle('PROJECT NEXUS | Global Operations Monitor')
        self.resize(1280, 800)
        self.browser = QWebEngineView()
        self.browser.setPage(ExternalPage(self.browser))
        self.channel = QWebChannel(self.browser.page())
        self.bridge = DesktopBridge(self)
        self.channel.registerObject('desktop', self.bridge)
        self.browser.page().setWebChannel(self.channel)
        script = QWebEngineScript()
        script.setName('nexus-desktop-flag')
        script.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentCreation)
        script.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
        resource = QFile(':/qtwebchannel/qwebchannel.js')
        bridge_js = ''
        if resource.open(QIODevice.OpenModeFlag.ReadOnly):
            bridge_js = bytes(resource.readAll()).decode('utf-8')
            resource.close()
        else:
            print('Desktop fullscreen bridge unavailable; F11 still works.')
        script.setSourceCode('window.NEXUS_DESKTOP = true;\n' + bridge_js +
            "\nif (typeof QWebChannel !== 'undefined' && window.qt && qt.webChannelTransport) "
            "new QWebChannel(qt.webChannelTransport, function(c){window.nexusDesktopBridge=c.objects.desktop;});")
        self.browser.page().scripts().insert(script)
        self.browser.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.browser.settings().setAttribute(QWebEngineSettings.WebAttribute.FullScreenSupportEnabled, True)
        self.browser.page().fullScreenRequested.connect(lambda request: request.accept())
        self.browser.setUrl(QUrl('\x68\x74\x74\x70\x3a\x2f\x2f\x31\x32\x37\x2e\x30\x2e\x30\x2e\x31\x3a' + str(port)))
        self.setCentralWidget(self.browser)
        self.shortcuts = []
        for key in ['F12', 'Ctrl+U', 'Ctrl+Shift+I']:
            shortcut = QShortcut(QKeySequence(key), self)
            shortcut.activated.connect(lambda: None)
            self.shortcuts.append(shortcut)
        shortcut = QShortcut(QKeySequence('F11'), self)
        shortcut.activated.connect(self.toggle_full)
        self.shortcuts.append(shortcut)

    def toggle_full(self):
        if self.isFullScreen():
            self.showMaximized()

        else:
            self.showFullScreen()
        self.browser.page().runJavaScript('if (window.setDesktopFullscreenState) setDesktopFullscreenState(' + ('true' if self.isFullScreen() else 'false') + ')')


# Created by Pragadeesh.
def choose_database():
    """Ask for a MySQL password; N opens without storage and Q closes."""
    print('\nPROJECT NEXUS - Optional MySQL connection')
    print('Enter N to skip MySQL, or Q to close the program.')
    while True:
        try:
            password = getpass.getpass('MySQL password (N = skip, Q = quit): ')
        except (EOFError, KeyboardInterrupt):
            print('\nClosing PROJECT NEXUS.')
            return False
        if password.lower() == 'n':
            os.environ['GODSEYE_NO_DB'] = '1'
            os.environ.pop('NEXUS_TRACKING', None)
            print('Continuing without MySQL. Tracking history will not be saved.')
            return True
        if password.lower() == 'q':
            return False
        os.environ['GODSEYE_NO_DB'] = '0'
        database.DB_CONFIG['password'] = password
        connection = database.get_connection()
        if connection is not None:
            connection.close()
            os.environ['NEXUS_TRACKING'] = '1'
            print('MySQL connected. Tracking can be saved.')
            return True
        print('Could not connect. Check the password, MySQL service, user and database; try again.')


def main():
    if '--prompt-mysql' in sys.argv and not choose_database():
        return 0
    database.create_table()
    try:
        http = make_server('127.0.0.1', 0, server.app, threaded=True)
    except OSError as error:
        print('Could not start the local server:', error)
        return 1
    threading.Thread(target=http.serve_forever, daemon=True).start()
    try:
        app = QApplication([arg for arg in sys.argv if arg != '--prompt-mysql'])
        win = MainWindow(http.server_port)
        win.showMaximized()
        return app.exec()
    finally:
        http.shutdown()
        http.server_close()

if __name__ == '__main__':
    sys.exit(main())

# Created by Pragadeesh.
