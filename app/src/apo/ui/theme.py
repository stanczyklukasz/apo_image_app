"""Czytelna ciemna paleta bazująca na standardowych kontrolkach Qt."""

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication


def apply_dark_theme(app: QApplication) -> None:
    app.setStyle("Fusion")
    p = QPalette()
    colors = {
        QPalette.ColorRole.Window: "#20252c",
        QPalette.ColorRole.WindowText: "#eef2f6",
        QPalette.ColorRole.Base: "#171c23",
        QPalette.ColorRole.AlternateBase: "#262d36",
        QPalette.ColorRole.ToolTipBase: "#252c35",
        QPalette.ColorRole.ToolTipText: "#eef2f6",
        QPalette.ColorRole.Text: "#eef2f6",
        QPalette.ColorRole.Button: "#2e3742",
        QPalette.ColorRole.ButtonText: "#eef2f6",
        QPalette.ColorRole.BrightText: "#ffffff",
        QPalette.ColorRole.Highlight: "#427eb7",
        QPalette.ColorRole.HighlightedText: "#ffffff",
        QPalette.ColorRole.PlaceholderText: "#9eacbd",
    }
    for role, hex_color in colors.items():
        p.setColor(role, QColor(hex_color))
    p.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, QColor("#82909f"))
    p.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, QColor("#82909f"))
    app.setPalette(p)
    app.setStyleSheet("""
        QToolBar { spacing: 5px; padding: 4px; border: 0; }
        QGroupBox { margin-top: 9px; }
        QGroupBox::title { subcontrol-origin: margin; left: 7px; padding: 0 4px; }
        QMenuBar, QStatusBar { background: #20252c; }
        QPushButton { min-height: 24px; padding: 3px 10px; }
        QToolTip { border: 1px solid #66788a; }
    """)
