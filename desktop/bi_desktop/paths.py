"""Where the desktop application finds its own files and keeps the user's data."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import platformdirs

APP_DIR_NAME = "Blasting Intelligence"
FROZEN = getattr(sys, "frozen", False)

if FROZEN:  # PyInstaller: bundled files are unpacked next to the executable (onedir build)
    BUNDLE = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    FRONTEND_DIST = BUNDLE / "frontend_dist"
    ICONS = BUNDLE / "desktop_icons"
else:  # running from a source checkout: python -m bi_desktop (from desktop/)
    REPO = Path(__file__).resolve().parents[2]
    BUNDLE = REPO / "backend"
    FRONTEND_DIST = REPO / "frontend" / "dist"
    ICONS = REPO / "desktop" / "icons"
    if str(BUNDLE) not in sys.path:
        sys.path.insert(0, str(BUNDLE))


def window_icon() -> str | None:
    """Icon for the window/taskbar. Windows Forms accepts only .ico (a PNG makes it throw and the program
    close at start); macOS takes the icon from the app bundle; Linux (Qt) uses the PNG."""
    if sys.platform.startswith("win"):
        f = ICONS / "icon.ico"
    elif sys.platform == "darwin":
        return None
    else:
        f = ICONS / "icon.png"
    return str(f) if f.is_file() else None


def user_root(override: str | None = None) -> Path:
    """Per-user data folder: Windows %LOCALAPPDATA%, macOS ~/Library/Application Support, Linux ~/.local/share."""
    p = Path(override or os.getenv("BI_DESKTOP_HOME") or platformdirs.user_data_dir(APP_DIR_NAME, appauthor=False))
    p.mkdir(parents=True, exist_ok=True)
    return p


def mode_dir(root: Path, mode: str) -> Path:
    """The site database and the demonstration never share a folder (same rule as the server)."""
    p = root / ("site" if mode == "site" else "demo")
    p.mkdir(parents=True, exist_ok=True)
    return p


def downloads_dir() -> Path:
    p = Path(platformdirs.user_downloads_dir()) / APP_DIR_NAME
    p.mkdir(parents=True, exist_ok=True)
    return p


class Prefs:
    """Launcher choices remembered between starts (desktop.json in the user data folder)."""

    def __init__(self, root: Path):
        self.file = root / "desktop.json"
        try:
            self.data = json.loads(self.file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            self.data = {}

    def get(self, key, default=None):
        return self.data.get(key, default)

    def update(self, **kw) -> None:
        self.data.update(kw)
        try:
            self.file.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
        except OSError:
            pass
