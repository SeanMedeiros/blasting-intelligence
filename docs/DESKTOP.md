# Desktop application — Windows, macOS, Linux

The desktop application is the complete Blasting Intelligence (same interface, same database, same reports)
packaged as a program for one workstation: no Python, no browser and no command line to install. It opens a
native window — Microsoft Edge WebView2 on Windows, WebKit on macOS, Qt WebEngine on Linux — on an application
server that runs inside the program and answers on `127.0.0.1` only (not reachable from the network).

| | Desktop application | Site server (`docs/DEPLOYMENT.md`) |
|---|---|---|
| Users | one workstation (several accounts can sign in on it) | every workstation of the site, in a browser |
| Database | SQLite in the user's data folder (or PostgreSQL, see below) | SQLite or PostgreSQL on the server |
| Install | installer / app / AppImage | Python, `setup.bat`, service, certificate |

## Download and install

Packages are published on the [releases page](../../../releases) (and as artifacts of the *Desktop* workflow):

| System | File | Install |
|---|---|---|
| Windows 10/11 x64 | `BlastingIntelligence-<version>-windows-x64-setup.exe` | Run it. Installs for the current user (no administrator rights); *Install for all users* is offered. Start menu: *Blasting Intelligence* and *Blasting Intelligence (demonstration)*. |
| Windows (no install) | `…-windows-x64-portable.zip` | Unzip, run `BlastingIntelligence.exe`. |
| macOS 11+ Apple silicon | `…-macos-arm64.dmg` | Open, drag *Blasting Intelligence* to *Applications*. |
| macOS 11+ Intel | `…-macos-x64.dmg` | Same. |
| Linux x86_64 (glibc 2.35+: Ubuntu 22.04+, Debian 12+, Fedora 36+) | `…-linux-x86_64.AppImage` | `chmod +x` the file and run it. |
| Linux (no AppImage) | `…-linux-x86_64.tar.gz` | Extract, run `BlastingIntelligence`. |

`SHA256SUMS.txt` on the release lists the checksum of every file.

**First start of an unsigned program.** The packages are not code-signed yet (a signing certificate is on the
roadmap), so the systems warn once:

* **Windows SmartScreen** — "Windows protected your PC": *More info* → *Run anyway*.
* **macOS Gatekeeper** — "cannot be opened because the developer cannot be verified": in *Applications*,
  right-click (Control-click) the app → *Open* → *Open*. On macOS 15+: *System Settings → Privacy & Security*
  → *Open Anyway*.
* **Linux** — some distributions need `libfuse2` for AppImages (`sudo apt install libfuse2`), or run it with
  `--appimage-extract-and-run`. A system without `libxcb-cursor0` needs that package for the window.

**Windows:** WebView2 is part of Windows 11 and of up-to-date Windows 10. If the window stays empty, install the
*Evergreen WebView2 Runtime* from Microsoft.

## First start

The start window offers two choices; each has its own folder and database, never mixed:

* **My site** — the site's records. The first start creates the administrator account and shows its one-time
  password once (also kept in `initial-admin-password.txt` in the data folder until it is changed). Sign in as
  `admin` with it: the application asks for a new password, then the *Getting started* checklist guides the
  set-up of master data, reference limits, KPI targets and user accounts, exactly as on the server.
* **Demonstration** — the fictional site with sample data (accounts in `docs/INSTALLATION.md`, password
  `Demo-2026!`). For training and evaluation.

*Open this choice directly next time* skips the start window. The menu **Site → Change site…** brings it back.

## Where the data is

| System | Folder |
|---|---|
| Windows | `%LOCALAPPDATA%\Blasting Intelligence\` |
| macOS | `~/Library/Application Support/Blasting Intelligence/` |
| Linux | `~/.local/share/Blasting Intelligence/` |

`site\` holds the site database (`blasting.db`), the evidence files, the 3D surveys, the logs and
`backups\`; `demo\` the demonstration. Uninstalling the program does **not** delete this folder.
**Site → Open data folder / Open backups folder** opens it.

Backups work as on the server: automatic every day at 02:30 while the program is open, and on demand in
*Settings → Database & backups*. Copy the backup files to another disk or a network folder regularly: a
workstation's disk is a single point of failure.

## Reports and exports

PDF reports and attachment previews open with the computer's PDF viewer or image viewer; a copy is kept in
`Downloads/Blasting Intelligence/`. CSV, LAS, PLY, XYZ and OBJ exports ask where to save the file.

## Settings (`settings.env`)

Optional. A file `settings.env` in the data folder (next to `desktop.json`) is read at start, with the same
syntax as the server's `server.env`:

```ini
BI_TIMEZONE=America/Toronto
BI_DEFAULT_LANGUAGE=fr
BI_BACKUP_DAILY_AT=12:30
BI_BACKUP_DIR=D:\Backups\Blasting
# A PostgreSQL database instead of the SQLite file (site mode):
# BI_DATABASE_URL=postgresql+psycopg://user:password@dbserver:5432/blasting
```

Network settings (`BI_HOST`, `BI_PORT`, certificates, `BI_PUBLIC_URL`) are ignored: the desktop program always
listens on `127.0.0.1` only. To share one database between several workstations, use the site server.

## Command line

```
BlastingIntelligence [--choose | --site | --demo] [--data-dir DIR] [--debug]
BlastingIntelligence --self-test [--no-gui] [--report FILE]
```

* `--site`, `--demo` open that choice directly (shortcuts); `--choose` shows the start window.
* `--data-dir` uses another data folder (for example on a USB disk for a portable installation).
* `--self-test` checks the installation without touching the user's data: it runs the demonstration in a
  temporary folder (database and migrations, sign-in, an API read, a PDF report, a 3D export) and opens the
  window to check that the interface appears. Exit code 0 when everything passed. The build pipeline runs it
  on every system.

On macOS the program inside the app is `"/Applications/Blasting Intelligence.app/Contents/MacOS/BlastingIntelligence"`.

## How it is built

* `desktop/bi_desktop/` — the launcher: start window, data folder per user (`platformdirs`), lock so that two
  windows never open the same database, application server in a thread on a free `127.0.0.1` port, native
  window (`pywebview`), downloads through a small script bridge (`bridge.js`) that hands files to the program
  for a save dialog or the system viewer.
* The server runs with `BI_DESKTOP_WINDOW=1`: its Content-Security-Policy additionally allows `'unsafe-eval'`
  (the window's script bridge builds its functions with `new Function`) and `blob:` reads. That policy is used
  only when the server listens on the loopback address; a network server never sends it.
* `desktop/BlastingIntelligence.spec` (PyInstaller, one folder), `desktop/build.py` (build + package per system:
  Inno Setup installer and zip, `.dmg`, AppImage and `.tar.gz`), `desktop/installer/windows.iss`.
* `.github/workflows/desktop.yml` builds on Windows, macOS (Apple silicon and Intel) and Linux, runs
  `--self-test` on the packaged program on each, and keeps the packages; a tag `v*` publishes them on the
  release.

Build locally on the target system:

```bash
pip install -r desktop/requirements.txt
python desktop/build.py          # packages in desktop/release/
```

From a source checkout, without packaging: `cd desktop && python -m bi_desktop`.

## Licences

The packages include Python and the Python libraries the application uses; their licence texts are in the
`licenses/` folder of the installation (index in `licenses/INDEX.txt`). The Linux package includes Qt and Qt for
Python (PySide6) under the LGPL-3.0, as separate unmodified shared libraries that can be replaced; sources at
download.qt.io and code.qt.io. The application itself is under the Apache License 2.0.

## Known limitations

* Not code-signed or notarized (warnings above).
* One workstation per database in site mode with SQLite. Several workstations → site server.
* The 3D viewer needs WebGL. On a computer without a usable graphics driver (some virtual machines and
  remote-desktop sessions) the 3D view shows a message; statistics, sections and exports still work.
* No automatic update: install the new version over the old one (data is kept; the database is migrated with
  a backup first at the next start).
