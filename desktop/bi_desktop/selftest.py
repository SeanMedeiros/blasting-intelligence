"""--self-test: checks an installed copy without touching the user's data.

Runs the demonstration in a temporary folder: database creation and migrations, sign-in, an API read, a PDF
report (ReportLab + fonts), a 3D survey export, then opens the window, waits for the interface to render and
checks the download bridge. Exit code 0 when every check passed. Used by the build pipeline on Windows,
macOS and Linux, and useful on a workstation after installation.
"""
from __future__ import annotations

import http.cookiejar
import json
import platform
import shutil
import sys
import tempfile
import threading
import time
import traceback
import urllib.request
from pathlib import Path

from . import paths
from .server import LocalServer


def run_self_test(args) -> int:
    results: list[dict] = []
    tmp = Path(tempfile.mkdtemp(prefix="bi-selftest-"))
    server = LocalServer("demo", tmp / "demo", tmp / "settings.env")
    (tmp / "demo").mkdir()

    def check(name, fn):
        t0 = time.monotonic()
        try:
            detail = fn()
            results.append({"check": name, "ok": True, "detail": detail, "s": round(time.monotonic() - t0, 2)})
        except Exception as e:  # noqa: BLE001
            results.append({"check": name, "ok": False, "detail": f"{type(e).__name__}: {e}",
                            "trace": traceback.format_exc(limit=4), "s": round(time.monotonic() - t0, 2)})
        r = results[-1]
        print(f"[{'PASS' if r['ok'] else 'FAIL'}] {name} ({r['s']} s) {r['detail'] or ''}", flush=True)
        return r["ok"]

    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

    def req(path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        r = urllib.request.Request(server.url + path, data=data, method="POST" if data else "GET",
                                   headers={"Content-Type": "application/json", "X-Requested-With": "XMLHttpRequest"})
        with opener.open(r, timeout=120) as resp:
            return resp.status, resp.headers, resp.read()

    def start():
        server.configure()
        server.start(timeout=300)
        return server.url

    def bundle():
        missing = [str(p) for p in (paths.FRONTEND_DIST / "index.html",) if not p.is_file()]
        from app import migrate
        mig = Path(migrate.BACKEND_DIR) / "migrations" / "versions"
        if not any(mig.glob("*.py")):
            missing.append(str(mig))
        if missing:
            raise FileNotFoundError(", ".join(missing))
        return f"frontend + {len(list(mig.glob('*.py')))} migrations"

    def health():
        s, _h, b = req("/api/health")
        return json.loads(b).get("status", s)

    def login():
        from app.config import DEMO_PASSWORD
        s, _h, b = req("/api/v1/auth/login", {"username": "admin", "password": DEMO_PASSWORD})
        return json.loads(b)["user"]["username"]

    def read_api():
        s, _h, b = req("/api/v1/dashboard")
        return f"{len(b)} bytes"

    def pdf():
        s, h, b = req("/api/v1/reports/kpi-monthly.pdf?month=2026-11&lang=fr")
        if not b.startswith(b"%PDF"):
            raise ValueError(f"not a PDF ({h.get('Content-Type')})")
        return f"{len(b) // 1024} KiB"

    def survey_export():
        s, _h, b = req("/api/v1/surveys")
        items = json.loads(b)
        items = items.get("items", items) if isinstance(items, dict) else items
        sid = items[0]["id"]
        s, h, b = req(f"/api/v1/surveys/{sid}/export?fmt=ply")
        if not b.startswith(b"ply"):
            raise ValueError("not a PLY file")
        return f"survey {sid}: {len(b) // 1024} KiB"

    ok = check("server start (demo data generated)", start)
    if ok:
        check("bundled files", bundle)
        check("health", health)
        if check("sign-in", login):
            check("API read", read_api)
            check("PDF report", pdf)
            check("3D survey export", survey_export)
        if not args.no_gui:
            check("window renders the interface", lambda: _gui_check(server.url))

    server.stop()
    shutil.rmtree(tmp, ignore_errors=True)
    passed = all(r["ok"] for r in results)
    summary = {"passed": passed, "platform": platform.platform(), "python": sys.version.split()[0],
               "frozen": paths.FROZEN, "checks": results}
    if args.report:
        Path(args.report).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("SELF-TEST " + ("PASSED" if passed else "FAILED"), flush=True)
    return 0 if passed else 1


def _gui_check(url: str) -> str:
    """Opens the real window and asks the page, through the same JS-to-Python channel the downloads use,
    what it shows. (evaluate_js is not used: it relies on eval(), which the application's CSP forbids.)"""
    import webview

    from .main import WINDOW_OPTIONS, _gui, _resource, start_options

    outcome: dict = {}
    got = threading.Event()

    class Probe:
        def report(self, text, bridge, api_names):
            text = " ".join(str(text).split())
            outcome["last"] = text[:120]
            if "Blasting Intelligence" in text and ("Sign in" in text or "Connexion" in text):
                outcome.update(text=text[:80], bridge=bool(bridge), api=api_names)
                got.set()

        def save_file(self, *a):  # same name as the real API, so the bridge finds it
            return {"error": "self-test"}

    from webview.menu import Menu, MenuAction

    # Same window options, menu, icon and persistent storage as a normal start (a Windows-only icon problem
    # once passed the self-test because the test window had no icon).
    window = webview.create_window("Blasting Intelligence — self-test", url + "/", js_api=Probe(),
                                   menu=[Menu("Site", [MenuAction("Quit", lambda: window.destroy())])], **WINDOW_OPTIONS)
    ask = ("window.pywebview && window.pywebview.api && window.pywebview.api.report("
           "document.body ? document.body.innerText.slice(0, 400) : '', !!window.__biDesktopBridge, "
           "Object.keys(window.pywebview.api).join(','))")

    def probe():
        deadline = time.monotonic() + 120
        try:
            while time.monotonic() < deadline and not got.is_set():
                try:
                    window.run_js(_resource("bridge.js"))
                    window.run_js(ask)
                except Exception as e:  # noqa: BLE001 - page not ready yet
                    outcome["last"] = repr(e)[:200]
                got.wait(1.5)
            if not got.is_set():
                outcome["error"] = f"the sign-in page did not appear within 120 s (last: {outcome.get('last')!r})"
        finally:
            time.sleep(0.5)
            window.destroy()

    storage = Path(tempfile.mkdtemp(prefix="bi-selftest-webview-"))
    try:
        webview.start(probe, **start_options(_gui(), storage))
    finally:
        shutil.rmtree(storage, ignore_errors=True)
    if "error" in outcome:
        raise RuntimeError(outcome["error"])
    if not outcome.get("bridge") or "save_file" not in outcome.get("api", ""):
        raise RuntimeError(f"download bridge not active ({outcome})")
    return outcome["text"]
