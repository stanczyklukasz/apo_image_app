"""Run GUI tests without opening desktop windows."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
