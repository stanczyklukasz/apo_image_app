"""Exercise startup and shutdown in a separate process to isolate Qt's event loop."""

import os
import subprocess
import sys
import textwrap


def test_entrypoint_shows_window_and_exits_when_it_is_closed() -> None:
    script = textwrap.dedent("""\
        import sys
        from PySide6.QtCore import QTimer
        from PySide6.QtWidgets import QApplication
        from apo.__main__ import main
        from apo.ui.main_window import MainWindow

        original_exec = QApplication.exec
        observed = []

        def close_main_window():
            windows = [
                window for window in QApplication.topLevelWidgets()
                if isinstance(window, MainWindow) and window.isVisible()
            ]
            observed.append(len(windows))
            for window in windows:
                window.close()

        def exec_with_automatic_close(self):
            QTimer.singleShot(0, close_main_window)
            return original_exec()

        QApplication.exec = exec_with_automatic_close
        exit_code = main()
        assert observed == [1], observed
        assert exit_code == 0, exit_code
        sys.exit(exit_code)
    """)
    environment = os.environ.copy()
    environment["QT_QPA_PLATFORM"] = "offscreen"

    result = subprocess.run(
        [sys.executable, "-c", script],
        env=environment,
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
