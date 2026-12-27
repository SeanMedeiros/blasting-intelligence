"""Builds the desktop application for the operating system it runs on.

    python desktop/build.py              # PyInstaller build + the package(s) of this OS, in desktop/release/
    python desktop/build.py --no-package # PyInstaller build only (desktop/dist/)

Windows  BlastingIntelligence-<v>-windows-x64-setup.exe (Inno Setup, if iscc is installed) and -portable.zip
macOS    BlastingIntelligence-<v>-macos-<arch>.dmg (drag to Applications)
Linux    BlastingIntelligence-<v>-linux-x86_64.AppImage (if appimagetool is available) and .tar.gz

Packages are not code-signed: Windows SmartScreen and macOS Gatekeeper warn on first start (see docs/DESKTOP.md).
"""
from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

DESK = Path(__file__).resolve().parent
REPO = DESK.parent
DIST = DESK / "dist"
BUILD = DESK / "build"
OUT = DESK / "release"
NAME = "BlastingIntelligence"


def version() -> str:
    sys.path.insert(0, str(REPO / "backend"))
    from app.config import APP_VERSION
    return APP_VERSION


def arch() -> str:
    m = platform.machine().lower()
    return {"amd64": "x64", "x86_64": "x86_64" if sys.platform.startswith("linux") else "x64",
            "arm64": "arm64", "aarch64": "arm64"}.get(m, m)


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True, **kw)


def windows_version_file(v: str) -> None:
    n = tuple(int(x) for x in (v.split(".") + ["0", "0", "0"])[:4])
    BUILD.mkdir(exist_ok=True)
    (BUILD / "version_info.txt").write_text(f"""VSVersionInfo(
  ffi=FixedFileInfo(filevers={n}, prodvers={n}, mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),
  kids=[StringFileInfo([StringTable('040904B0', [
    StringStruct('CompanyName', 'Sean Carlos Medeiros Souza'),
    StringStruct('FileDescription', 'Blasting Intelligence'),
    StringStruct('FileVersion', '{v}'),
    StringStruct('InternalName', '{NAME}'),
    StringStruct('LegalCopyright', 'Copyright 2026 Sean Carlos Medeiros Souza. Apache License 2.0'),
    StringStruct('OriginalFilename', '{NAME}.exe'),
    StringStruct('ProductName', 'Blasting Intelligence'),
    StringStruct('ProductVersion', '{v}')])]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])]
)
""", encoding="utf-8")


LGPL_NOTE = """Qt and Qt for Python (PySide6), used by the Linux package for its window, are licensed under the
GNU Lesser General Public License v3 (LGPL-3.0). They are shipped unmodified as separate shared libraries in
_internal/PySide6 and may be replaced by compatible builds. Their source code is available from
https://download.qt.io/official_releases/qt/ and https://code.qt.io/cgit/pyside/pyside-setup.git/ ; on request,
the maintainer provides the exact source versions used for a release.
"""


def collect_licences() -> Path:
    """Licence files of every Python package in the build environment → build/licenses (shipped in the package),
    with an index. The packages carry their licences in their metadata (License-File / LICENSE* / COPYING*)."""
    import importlib.metadata as md
    import re

    from packaging.requirements import Requirement

    # Packages shipped = the requirements of the desktop application and everything they depend on.
    roots = []
    for line in (DESK / "requirements.txt").read_text().splitlines() + (REPO / "backend" / "requirements.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        if line and not line.startswith("-r"):
            roots.append(line)
    skip = {"pytest", "httpx", "pypdf", "pyinstaller"}  # test tools and the packager are not shipped
    seen: dict[str, md.Distribution] = {}
    todo = []
    for r in roots:
        req = Requirement(r)
        if req.name.lower() not in skip and (req.marker is None or req.marker.evaluate()):
            todo.append((req.name, set(req.extras)))
    while todo:
        name, extras = todo.pop()
        key = re.sub(r"[-_.]+", "-", name).lower()
        try:
            dist = md.distribution(name)
        except md.PackageNotFoundError:
            continue
        if key in seen and not extras:
            continue
        seen[key] = dist
        for r in dist.requires or []:
            req = Requirement(r)
            env_ok = req.marker is None or any(req.marker.evaluate({"extra": e}) for e in (extras or {""}))
            if env_ok:
                todo.append((req.name, set(req.extras)))

    dest = BUILD / "licenses"
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    rows = [f"Python {platform.python_version()}  —  PSF-2.0 (https://docs.python.org/3/license.html)"]
    for key in sorted(seen):
        dist = seen[key]
        name = dist.metadata["Name"]
        lic = dist.metadata.get("License-Expression") or dist.metadata.get("License") or ""
        if len(lic) > 80 or "\n" in lic:
            lic = ""
        if not lic:
            lic = next((c.split("::")[-1].strip() for c in dist.metadata.get_all("Classifier") or [] if c.startswith("License ::")), "see files")
        files = [f for f in (dist.files or []) if f.name.upper().startswith(("LICEN", "COPYING", "NOTICE", "AUTHORS"))]
        out = dest / name
        for f in files:
            try:
                out.mkdir(exist_ok=True)
                (out / f.name).write_bytes(Path(dist.locate_file(f)).read_bytes())
            except OSError:
                pass
        rows.append(f"{name} {dist.version}  —  {lic}")
    (dest / "INDEX.txt").write_text("Python packages included in this desktop package, with their licences\n"
                                    "(licence texts in the folder of each package)\n\n" + "\n".join(rows) + "\n\n"
                                    + LGPL_NOTE, encoding="utf-8")
    return dest


def pyinstaller() -> None:
    collect_licences()
    shutil.rmtree(DIST, ignore_errors=True)
    run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--distpath", DIST, "--workpath", BUILD / "pyi",
         DESK / "BlastingIntelligence.spec"])


def zip_dir(src: Path, dest: Path, root: str) -> None:
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file():
                z.write(f, Path(root) / f.relative_to(src))


def package_windows(v: str) -> list[Path]:
    src = DIST / NAME
    out = [OUT / f"{NAME}-{v}-windows-x64-portable.zip"]
    zip_dir(src, out[0], f"{NAME}-{v}")
    iscc = shutil.which("iscc") or next((p for p in (Path(os.environ.get("ProgramFiles(x86)", "")) / "Inno Setup 6" / "ISCC.exe",
                                                    Path(os.environ.get("ProgramFiles", "")) / "Inno Setup 6" / "ISCC.exe")
                                         if p.is_file()), None)
    if iscc:
        run([iscc, f"/DAppVersion={v}", f"/DSourceDir={src}", f"/DOutputDir={OUT}", DESK / "installer" / "windows.iss"])
        out.append(OUT / f"{NAME}-{v}-windows-x64-setup.exe")
    else:
        print("Inno Setup (iscc) not found: installer skipped, portable zip only")
    return out


def package_macos(v: str) -> list[Path]:
    app = DIST / "Blasting Intelligence.app"
    stage = BUILD / "dmg"
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    run(["ditto", app, stage / app.name])
    (stage / "Applications").symlink_to("/Applications")
    dmg = OUT / f"{NAME}-{v}-macos-{arch()}.dmg"
    run(["hdiutil", "create", "-volname", f"Blasting Intelligence {v}", "-srcfolder", stage, "-fs", "HFS+",
         "-format", "UDZO", "-ov", dmg])
    return [dmg]


DESKTOP_ENTRY = """[Desktop Entry]
Type=Application
Name=Blasting Intelligence
GenericName=Drilling and blasting records
Comment=Drilling, blasting, 3D scanning and technical performance
Exec=BlastingIntelligence %U
Icon=blasting-intelligence
Categories=Office;Engineering;
Terminal=false
StartupWMClass=BlastingIntelligence
"""


def package_linux(v: str) -> list[Path]:
    src = DIST / NAME
    shutil.copy(DESK / "icons" / "icon.png", src / "blasting-intelligence.png")
    (src / "blasting-intelligence.desktop").write_text(DESKTOP_ENTRY.replace("Exec=BlastingIntelligence", "Exec=./BlastingIntelligence"), encoding="utf-8")
    tgz = OUT / f"{NAME}-{v}-linux-{arch()}.tar.gz"
    with tarfile.open(tgz, "w:gz") as t:
        t.add(src, arcname=f"{NAME}-{v}")
    out = [tgz]
    tool = shutil.which("appimagetool") or os.environ.get("APPIMAGETOOL")
    if tool:
        appdir = BUILD / "AppDir"
        shutil.rmtree(appdir, ignore_errors=True)
        shutil.copytree(src, appdir / "usr" / "lib" / NAME, symlinks=True)
        (appdir / "AppRun").write_text('#!/bin/sh\nHERE="$(dirname "$(readlink -f "$0")")"\n'
                                       f'exec "$HERE/usr/lib/{NAME}/{NAME}" "$@"\n', encoding="utf-8")
        (appdir / "AppRun").chmod(0o755)
        shutil.copy(DESK / "icons" / "icon.png", appdir / "blasting-intelligence.png")
        (appdir / "blasting-intelligence.desktop").write_text(DESKTOP_ENTRY, encoding="utf-8")
        img = OUT / f"{NAME}-{v}-linux-{arch()}.AppImage"
        run([tool, "--no-appstream", appdir, img], env={**os.environ, "ARCH": platform.machine()})
        out.append(img)
    else:
        print("appimagetool not found: AppImage skipped, tar.gz only")
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--no-package", action="store_true")
    args = p.parse_args()
    v = version()
    if sys.platform.startswith("win"):
        windows_version_file(v)
    if not (REPO / "frontend" / "dist" / "index.html").is_file():
        sys.exit("frontend/dist is missing: build the interface first (cd frontend && npm ci && npm run build)")
    pyinstaller()
    if args.no_package:
        return 0
    OUT.mkdir(exist_ok=True)
    if sys.platform.startswith("win"):
        files = package_windows(v)
    elif sys.platform == "darwin":
        files = package_macos(v)
    else:
        files = package_linux(v)
    for f in files:
        print(f"{f.name}: {f.stat().st_size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
