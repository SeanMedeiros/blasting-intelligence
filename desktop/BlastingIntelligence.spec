# PyInstaller build of the desktop application (Windows, macOS, Linux). Run through desktop/build.py.
# -*- mode: python ; coding: utf-8 -*-
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

DESK = Path(SPECPATH)
REPO = DESK.parent
BACKEND = REPO / "backend"
sys.path.insert(0, str(BACKEND))
sys.path.insert(0, str(DESK))

from app.config import APP_VERSION  # noqa: E402

NAME = "BlastingIntelligence"
IS_MAC = sys.platform == "darwin"
IS_WIN = sys.platform.startswith("win")

datas = [
    (str(BACKEND / "alembic.ini"), "."),
    (str(BACKEND / "migrations"), "migrations"),          # Alembic reads the revision files from disk
    (str(REPO / "frontend" / "dist"), "frontend_dist"),
    (str(DESK / "icons"), "desktop_icons"),
    (str(DESK / "bi_desktop" / "launcher.html"), "bi_desktop"),
    (str(DESK / "bi_desktop" / "bridge.js"), "bi_desktop"),
    (str(REPO / "LICENSE"), "."),
    (str(REPO / "NOTICE"), "."),
    (str(REPO / "THIRD_PARTY_NOTICES.md"), "."),
    (str(DESK / "build" / "licenses"), "licenses"),         # written by build.py: Python packages' licences
]
datas += collect_data_files("reportlab")       # standard fonts and their metrics
datas += collect_data_files("webview")         # pywebview's JavaScript
datas += collect_data_files("tzdata")          # time zones on Windows (no system database)

hiddenimports = (
    collect_submodules("app")                  # routers, locales and seed modules are imported by name
    + collect_submodules("uvicorn")
    + ["bi_desktop.selftest", "alembic.runtime.migration", "alembic.ddl.sqlite", "alembic.ddl.postgresql",
       "psycopg_binary", "sqlalchemy.dialects.sqlite", "sqlalchemy.dialects.postgresql.psycopg"]
)
excludes = ["tkinter", "pytest", "IPython", "jupyter", "notebook", "PySide2", "PyQt5", "PyQt6", "gi",
            "pandas", "numba", "llvmlite", "lxml", "bs4", "fsspec", "sympy", "pyarrow", "dask", "sklearn",
            "matplotlib.backends.backend_qtagg", "matplotlib.backends.backend_tkagg"]
if not sys.platform.startswith("linux"):
    excludes += ["PySide6", "shiboken6", "qtpy"]              # Windows (WebView2) and macOS (WebKit) use the system web view

a = Analysis(
    [str(DESK / "run_desktop.py")],
    pathex=[str(BACKEND), str(DESK)],
    datas=datas,
    hiddenimports=hiddenimports,
    excludes=excludes,
    noarchive=False,
)

# Linux (PySide6): Qt WebEngine needs Core, Gui, Widgets, Network, Qml/Quick, WebChannel, Positioning, PrintSupport, OpenGL
# and the platform plugins. The rest of the Qt modules PyQt6 ships (Quick 3D, Quick Controls styles, multimedia,
# QML imports, translations of other languages, Designer and tools) is left out of the package.
_QT_DROP = ("Quick3D", "QuickControls2", "QuickDialogs2", "QuickParticles", "QuickTimeline", "QuickVectorImage",
            "Multimedia", "SpatialAudio", "ShaderTools", "Charts", "DataVisualization", "Graphs", "Pdf", "Bluetooth",
            "Nfc", "Sensors", "SerialPort", "SerialBus", "TextToSpeech", "RemoteObjects", "Designer", "Help",
            "Sql", "Test", "Location", "Scxml", "StateMachine", "VirtualKeyboard", "3DCore", "3DRender",
            "3DInput", "3DLogic", "3DExtras", "3DAnimation", "Lottie", "Labs", "WebView", "HttpServer")
_KEEP_LOCALES = ("en-US", "en-GB", "fr", "fr-CA", "pt-BR", "pt-PT", "es")


def _keep(entry):
    dest = entry[0].replace("\\", "/")
    if "PySide6/" not in dest:
        return True
    if "/qml/" in dest:
        return False
    name = dest.rsplit("/", 1)[-1]
    if "/translations/qtwebengine_locales/" in dest:
        return name.split(".")[0] in _KEEP_LOCALES
    if "/translations/" in dest:
        return name.split(".")[0].split("_", 1)[-1] in ("en", "fr", "pt", "pt_BR", "es")
    if "/PySide6/" in "/" + dest and name.split(".")[0] in ("designer", "assistant", "linguist", "lupdate", "lrelease",
                                                             "qmlls", "qmllint", "qmlformat", "balsam", "balsamui",
                                                             "uic", "rcc", "qsb", "svgtoqml", "qmlcachegen"):
        return False
    return not any(f"Qt6{m}" in name or f"Qt{m}" in name for m in _QT_DROP)


if sys.platform.startswith("linux"):
    a.binaries = [b for b in a.binaries if _keep(b)]
    a.datas = [d for d in a.datas if _keep(d)]

pyz = PYZ(a.pure)

icon = str(DESK / "icons" / ("icon.ico" if IS_WIN else "icon.icns" if IS_MAC else "icon.png"))
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name=NAME,
    console=False,
    icon=icon,
    upx=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    version=str(DESK / "build" / "version_info.txt") if IS_WIN else None,
)
coll = COLLECT(exe, a.binaries, a.datas, name=NAME, upx=False)

if IS_MAC:
    app = BUNDLE(
        coll,
        name="Blasting Intelligence.app",
        icon=icon,
        bundle_identifier="io.github.seanmedeiros.blastingintelligence",
        version=APP_VERSION,
        info_plist={
            "CFBundleName": "Blasting Intelligence",
            "CFBundleDisplayName": "Blasting Intelligence",
            "CFBundleShortVersionString": APP_VERSION,
            "CFBundleVersion": APP_VERSION,
            "NSHighResolutionCapable": True,
            "LSMinimumSystemVersion": "11.0",
            "LSApplicationCategoryType": "public.app-category.business",
            "NSHumanReadableCopyright": "Copyright 2026 Sean Carlos Medeiros Souza — Apache License 2.0",
        },
    )
