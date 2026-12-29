"""Blasting Intelligence for Windows, macOS and Linux.

One native window (WebView2 on Windows, WKWebView on macOS, Qt WebEngine on Linux) showing the same
interface as the web version. The window opens one of:

* My site        — the site's records, in the user's data folder (SQLite by default; BI_DATABASE_URL in
                   settings.env for a PostgreSQL database);
* Demonstration  — fictional site in a separate folder, never mixed with the site's records.

The application server runs inside this process and listens on 127.0.0.1 only. For several users sharing one
database over the site network, the network server (python -m app.serve) is used from a web browser instead.

Command line (also for shortcuts and scripts):
    BlastingIntelligence [--choose | --site | --demo] [--data-dir DIR] [--debug]
    BlastingIntelligence --self-test [--no-gui] [--report FILE]
"""
from __future__ import annotations

import argparse
import base64
import logging
import os
import subprocess
import sys
import threading
from pathlib import Path

from . import paths
from .server import AlreadyRunning, LocalServer

log = logging.getLogger("bi_desktop")
HERE = Path(__file__).resolve().parent
TITLE = "Blasting Intelligence"


def _resource(name: str) -> str:
    return (HERE / name).read_text(encoding="utf-8")


def open_with_system(path: str | Path) -> None:
    """Opens a file or folder with the program the user chose for it (PDF viewer, file manager)."""
    p = str(path)
    if sys.platform.startswith("win"):
        os.startfile(p)  # noqa: S606 - user's own file
    elif sys.platform == "darwin":
        subprocess.Popen(["open", p])
    else:
        subprocess.Popen(["xdg-open", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def relaunch(*args: str) -> None:
    """Starts a new copy of the application (the backend settings are fixed once a site is open)."""
    cmd = [sys.executable, *args] if paths.FROZEN else [sys.executable, "-m", "bi_desktop", *args]
    kw = {"cwd": str(HERE.parent)} if not paths.FROZEN else {}
    if sys.platform.startswith("win"):
        kw["creationflags"] = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    else:
        kw["start_new_session"] = True
    subprocess.Popen(cmd, **kw)


def _safe_name(name: str) -> str:
    keep = "".join(c if c.isalnum() or c in " ._-()" else "_" for c in name).strip(" .")
    return keep or "download"


class Api:
    """Functions the launcher page and the download bridge call (window.pywebview.api.*)."""

    def __init__(self, desktop: "Desktop"):
        self._d = desktop

    def state(self):
        p = self._d.prefs
        return {"remember": bool(p.get("remember")), "lang": p.get("lang"),
                "autostart": self._d.autostart}

    def open(self, mode: str, remember: bool = False, lang: str = "en"):
        self._d.autostart = None
        return self._d.open(mode, remember, lang)

    def set_lang(self, lang: str):
        if lang in ("en", "fr"):
            self._d.prefs.update(lang=lang)

    def go(self):
        threading.Timer(0.1, self._d.load_app).start()
        return {"ok": True}

    def save_file(self, name: str, data_b64: str, open_after: bool = False):
        return self._d.save_file(name, data_b64, open_after)


class Desktop:
    def __init__(self, args):
        self.args = args
        self.root = paths.user_root(args.data_dir)
        self.prefs = paths.Prefs(self.root)
        self.server: LocalServer | None = None
        self.app_url: str | None = None
        self.mode: str | None = None
        self.window = None
        self.bridge = _resource("bridge.js")
        self.autostart = self._initial_choice()

    def _initial_choice(self) -> str | None:
        a = self.args
        if a.site:
            return "site"
        if a.demo:
            return "demo"
        if a.choose or not self.prefs.get("remember"):
            return None
        return self.prefs.get("mode")

    # ------------------------------------------------------------------ opening a site
    def open(self, mode: str, remember: bool, lang: str):
        if mode not in ("site", "demo"):
            return {"error": "unknown choice"}
        if self.mode and self.mode != mode:
            # The backend of this process is already set up for another folder: start a fresh copy.
            relaunch(f"--{mode}")
            self.window.destroy()
            return {"ok": True}
        prefs = {"mode": mode, "remember": bool(remember), "lang": lang}
        try:
            if self.server is None:
                self.server = LocalServer(mode, paths.mode_dir(self.root, mode), self.root / "settings.env")
                self.server.configure()
                self.server.start()
        except AlreadyRunning:
            self.server = None
            return {"error": "already-running"}
        except Exception as e:  # noqa: BLE001 - shown in the launcher
            log.exception("start-up failed")
            if self.server:
                self.server.stop()
            self.server = None
            return {"error": f"{type(e).__name__}: {e}"}
        self.mode = mode
        self.app_url = self.server.url
        self.prefs.update(**prefs)
        f = self.server.initial_password_file()
        if mode == "site" and f:
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("password:"):
                    return {"admin_password": line.split(":", 1)[1].strip()}
        threading.Timer(0.1, self.load_app).start()  # after this call has answered the launcher page
        return {"ok": True}

    def load_app(self):
        title = TITLE + (" — Demonstration" if self.mode == "demo" else "")
        self.window.set_title(title)
        self.window.load_url(self.app_url + "/")

    def on_loaded(self, *_):
        if self.app_url and (self.window.get_current_url() or "").startswith(self.app_url):
            try:
                self.window.run_js(self.bridge)
            except Exception:  # noqa: BLE001
                log.exception("download bridge not installed")

    # ------------------------------------------------------------------ downloads
    def save_file(self, name: str, data_b64: str, open_after: bool):
        import webview

        name = _safe_name(name)
        try:
            data = base64.b64decode(data_b64)
            if open_after:  # report or photo to look at: keep a copy in Downloads/Blasting Intelligence and open it
                target = paths.downloads_dir() / name
                stem, suffix, n = target.stem, target.suffix, 1
                while target.exists():
                    n += 1
                    target = target.with_name(f"{stem} ({n}){suffix}")
            else:
                chosen = self.window.create_file_dialog(webview.FileDialog.SAVE, directory=str(paths.downloads_dir()),
                                                        save_filename=name)
                if not chosen:
                    return {"cancelled": True}
                target = Path(chosen if isinstance(chosen, str) else chosen[0])
            target.write_bytes(data)
            if open_after:
                open_with_system(target)
            return {"path": str(target), "message": f"Saved: {target}"}
        except Exception as e:  # noqa: BLE001
            log.exception("save failed")
            return {"error": f"Could not save {name}: {e}"}

    # ------------------------------------------------------------------ menu
    def _data_folder(self) -> Path:
        return paths.mode_dir(self.root, self.mode) if self.mode else self.root

    def menu(self):
        from webview.menu import Menu, MenuAction, MenuSeparator

        def change():
            relaunch("--choose")
            self.window.destroy()

        return [
            Menu("Site", [
                MenuAction("Change site…", change),
                MenuSeparator(),
                MenuAction("Open data folder", lambda: open_with_system(self._data_folder())),
                MenuAction("Open backups folder", lambda: open_with_system(self._data_folder() / "backups")
                           if (self._data_folder() / "backups").is_dir() else open_with_system(self._data_folder())),
                MenuAction("Open downloads folder", lambda: open_with_system(paths.downloads_dir())),
                MenuSeparator(),
                MenuAction("Reload", lambda: self.window.load_url(self.app_url + "/") if self.app_url else None),
                MenuAction("Quit", lambda: self.window.destroy()),
            ]),
            Menu("Help", [
                MenuAction("Desktop guide (web)", lambda: _open_web("docs/DESKTOP.md")),
                MenuAction("User guide (web)", lambda: _open_web("docs/user-guide/README.md")),
                MenuAction("Report a problem (web)", lambda: _open_web("issues", tree=False)),
            ]),
        ]

    # ------------------------------------------------------------------ run
    def run(self) -> int:
        import webview

        webview.settings["ALLOW_DOWNLOADS"] = True  # fallback for downloads the bridge does not handle
        webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True
        self.window = webview.create_window(TITLE, html=_resource("launcher.html"), js_api=Api(self),
                                            menu=self.menu(), **WINDOW_OPTIONS)
        self.window.events.loaded += self.on_loaded
        gui = _gui()
        if gui == "qt":
            _style_qt()
        storage = self.root / "webview"
        storage.mkdir(exist_ok=True)
        try:
            webview.start(**start_options(gui, storage, self.args.debug))
        finally:
            if self.server:
                self.server.stop()
        return 0


# Shared with the self-test, so that it opens the window exactly as a normal start does.
WINDOW_OPTIONS = dict(width=1440, height=900, min_size=(1024, 680), background_color="#0b1220",
                      text_select=True, zoomable=True)


def start_options(gui, storage: Path | None, debug: bool = False) -> dict:
    opts = dict(gui=gui, debug=debug, icon=paths.window_icon())
    if storage is not None:
        opts.update(private_mode=False, storage_path=str(storage))
    return opts


REPO_URL = "https://github.com/SeanMedeiros/blasting-intelligence"


def _open_web(path: str, tree: bool = True) -> None:
    import webbrowser

    webbrowser.open(f"{REPO_URL}/blob/main/{path}" if tree else f"{REPO_URL}/{path}")


def _gui() -> str | None:
    # Linux: the Qt WebEngine shipped inside the package (no system WebKitGTK needed). Windows/macOS: native.
    gui = os.getenv("BI_DESKTOP_GUI") or ("qt" if sys.platform.startswith("linux") else None)
    if gui == "qt":
        os.environ.setdefault("QT_API", "pyside6")  # Qt for Python (LGPL), shipped as separate replaceable libraries
        # Without a usable GPU driver (virtual machine, remote session) Chromium refuses WebGL unless its
        # software renderer is allowed; the window only ever shows this application's own pages.
        flags = os.environ.get("QTWEBENGINE_CHROMIUM_FLAGS", "")
        if "swiftshader" not in flags:
            os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = (flags + " --enable-unsafe-swiftshader").strip()
    return gui


QT_STYLE = """
QMenuBar { background: #121b2c; color: #e7ecf3; border-bottom: 1px solid #26324a; }
QMenuBar::item { padding: 4px 10px; background: transparent; }
QMenuBar::item:selected { background: #26324a; }
QMenu { background: #121b2c; color: #e7ecf3; border: 1px solid #26324a; }
QMenu::item { padding: 5px 22px; }
QMenu::item:selected { background: #e8742c; color: #0b1220; }
QMenu::separator { height: 1px; background: #26324a; margin: 4px 8px; }
"""


def _style_qt() -> None:
    """Linux window: menu colours matching the application (the Qt application is created here, before
    pywebview reuses it; Qt WebEngine must be imported before it exists)."""
    try:
        import webview.platforms.qt  # noqa: F401
        from qtpy.QtWidgets import QApplication

        app = QApplication.instance() or QApplication(sys.argv)
        app.setApplicationName(TITLE)
        app.setDesktopFileName("blasting-intelligence")  # taskbar icon under Wayland (matches the .desktop file)
        app.setStyleSheet(QT_STYLE)
    except Exception:  # noqa: BLE001 - cosmetic only
        log.exception("Qt style not applied")


def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="BlastingIntelligence", description="Blasting Intelligence desktop application")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--choose", action="store_true", help="show the site choice even if one was remembered")
    g.add_argument("--site", action="store_true", help="open my site (database on this computer)")
    g.add_argument("--demo", action="store_true", help="open the demonstration (fictional data)")
    g.add_argument("--self-test", action="store_true", help="check this installation and exit")
    p.add_argument("--no-gui", action="store_true", help="--self-test: skip the window check")
    p.add_argument("--report", metavar="FILE", help="--self-test: write the result as JSON")
    p.add_argument("--data-dir", metavar="DIR", help="data folder (default: the user's application data folder)")
    p.add_argument("--debug", action="store_true", help="web inspector and verbose log")
    # macOS passes -psn_… when started from Finder on old systems; ignore unknown arguments.
    args, _unknown = p.parse_known_args(argv)
    return args


def main(argv=None) -> int:
    args = parse_args(argv)
    if sys.stdout is None or sys.stderr is None:  # windowed build (no console): keep a log next to the data
        log_file = open(paths.user_root(args.data_dir) / "desktop.log", "a", encoding="utf-8", buffering=1)  # noqa: SIM115
        sys.stdout = sys.stdout or log_file
        sys.stderr = sys.stderr or log_file
    logging.basicConfig(level=logging.DEBUG if args.debug else logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    if args.self_test:
        from .selftest import run_self_test
        return run_self_test(args)
    return Desktop(args).run()


if __name__ == "__main__":
    sys.exit(main())
