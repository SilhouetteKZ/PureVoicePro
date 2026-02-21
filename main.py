import sys
import os

from purevoice.utils.paths import get_ffmpeg_path, get_icon_path

# Add bundled FFmpeg to PATH so subprocess calls find it
os.environ["PATH"] = os.path.dirname(get_ffmpeg_path()) + os.pathsep + os.environ.get("PATH", "")

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPalette, QColor
from qfluentwidgets import setTheme, Theme


def _apply_dark_palette(app: QApplication):
    """Force dark palette for all standard Qt widgets."""
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(32, 32, 32))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.Base, QColor(40, 40, 40))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(50, 50, 50))
    palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.Button, QColor(50, 50, 50))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 50, 50))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(0, 120, 212))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(50, 50, 50))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
    app.setPalette(palette)


def main():
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)

    # Set app icon globally
    ico = get_icon_path()
    if os.path.isfile(ico):
        app.setWindowIcon(QIcon(ico))

    # Always use dark theme
    setTheme(Theme.DARK)
    _apply_dark_palette(app)

    # Create and show main window
    from purevoice.ui.main_window import PureVoiceWindow
    window = PureVoiceWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
