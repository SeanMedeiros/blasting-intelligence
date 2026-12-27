"""The application server, run inside the desktop process on 127.0.0.1 only.

The backend reads its settings from BI_* environment variables when it is first imported, so configure()
must run before anything imports `app`. One process serves one data folder (site or demonstration);
switching restarts the desktop application.
"""
from __future__ import annotations

import os
import socket
import sys
import threading
import time
import urllib.request
from pathlib import Path

from . import paths


class AlreadyRunning(RuntimeError):
    pass


class _Lock:
    """Exclusive lock on the data folder: two windows must never write the same database."""

    def __init__(self, folder: Path):
        self.path = folder / ".desktop.lock"
        self.fh = None

    def acquire(self) -> None:
        self.fh = open(self.path, "a+")
        try:
            if os.name == "nt":
                import msvcrt
                self.fh.seek(0)
                msvcrt.locking(self.fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as e:
            self.fh.close()
            self.fh = None
            raise AlreadyRunning(str(self.path.parent)) from e

    def release(self) -> None:
        if self.fh:
            try:
                self.fh.close()
            finally:
                self.fh = None


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class LocalServer:
    def __init__(self, mode: str, data_dir: Path, settings_file: Path):
        self.mode, self.data_dir, self.settings_file = mode, data_dir, settings_file
        self.lock = _Lock(data_dir)
        self.port = 0
        self.server = None
        self.thread: threading.Thread | None = None
        self.error: BaseException | None = None

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    def configure(self) -> None:
        if "app.config" in sys.modules:
            raise RuntimeError("the backend is already configured in this process")
        self.lock.acquire()
        self.port = free_port()
        env = {
            "BI_MODE": "demo" if self.mode == "demo" else "production",
            "BI_DATA_DIR": str(self.data_dir),
            "BI_HOST": "127.0.0.1",
            "BI_PORT": str(self.port),
            "BI_FRONTEND_DIST": str(paths.FRONTEND_DIST),
            "BI_TLS_DIR": str(self.data_dir / "tls"),
            # Optional per-user settings (BI_TIMEZONE, BI_BACKUP_DAILY_AT, BI_DATABASE_URL …), same syntax as server.env
            "BI_ENV_FILE": str(self.settings_file),
            "BI_DESKTOP_WINDOW": "1",
        }
        for k, v in env.items():
            os.environ[k] = v
        # Settings that would make no sense in a desktop window are forced off even if settings.env sets them.
        for k in ("BI_TLS_CERT", "BI_TLS_KEY", "BI_HTTP_REDIRECT_PORT", "BI_PUBLIC_URL"):
            os.environ[k] = ""

    def start(self, timeout: float = 120) -> None:
        import uvicorn

        from app import config, serve  # noqa: F401  (imported after configure())
        from app.main import app as asgi_app

        if config.HOST != "127.0.0.1" or config.HTTPS:
            raise RuntimeError("desktop server must listen on 127.0.0.1 over HTTP")
        cfg = uvicorn.Config(asgi_app, host="127.0.0.1", port=self.port, log_config=serve.log_config(),
                             proxy_headers=False, server_header=False, lifespan="on")
        self.server = uvicorn.Server(cfg)

        def run():
            try:
                self.server.run()
            except BaseException as e:  # noqa: BLE001 - reported to the launcher window
                self.error = e

        self.thread = threading.Thread(target=run, name="bi-server", daemon=True)
        self.thread.start()
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.error or not self.thread.is_alive():
                raise RuntimeError(f"the server stopped during start-up: {self.error!r}")
            try:
                with urllib.request.urlopen(self.url + "/api/health", timeout=2) as r:
                    if r.status == 200:
                        return
            except OSError:
                pass
            time.sleep(0.25)
        raise TimeoutError("the server did not answer within %d s" % timeout)

    def initial_password_file(self) -> Path | None:
        f = self.data_dir / "initial-admin-password.txt"
        return f if f.is_file() else None

    def stop(self) -> None:
        if self.server is not None:
            self.server.should_exit = True
        if self.thread is not None:
            self.thread.join(timeout=15)
        self.lock.release()
