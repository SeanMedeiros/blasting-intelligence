# Configuration reference

All settings are optional and have safe defaults. They are read when the server starts, in this order of
priority:

1. **Environment variables** (`BI_…`).
2. The **settings file**: `server.env` in the installation folder for a site server (template:
   `server.env.example`), `settings.env` in the data folder for the desktop application. One `BI_NAME=value` per
   line; `#` starts a comment.
3. The defaults below.

Restart the server (or the desktop application) after a change. `python -m app.serve --check` (from `backend/`)
checks a site server's settings without starting it.

## Operation

| Variable | Default | Description |
|---|---|---|
| `BI_MODE` | `production` | `production` (real date, empty database at first start) or `demo` (fictional site, fixed date). The two never share a folder or a database. |
| `BI_TIMEZONE` | `America/Toronto` | Site time zone (IANA name): "today", due dates and timestamps. |
| `BI_DEFAULT_LANGUAGE` | `en` | Site language (`en` / `fr`): default record templates and texts the system writes into records. Each user still chooses EN / FR for screens and reports. Set it before the first start. |
| `BI_DEMO_TODAY` | `2026-12-04` | Demonstration only: the fixed date of the fictional site. |
| `BI_DEMO_PASSWORD` | `Demo-2026!` | Demonstration only: password of the demonstration accounts (applied when the demo is regenerated). |
| `BI_POST_BLAST_REVIEW_DAYS` | `5` | The post-blast review created when a blast is fired is due this many days later. |
| `BI_ATTACHMENT_MAX_MB` | `25` | Maximum size of one evidence file. |

## Data and database

| Variable | Default | Description |
|---|---|---|
| `BI_DATA_DIR` | `data/` (production), `data/demo/` (demo) | Database file (SQLite), evidence files, 3D surveys, logs and backups. Desktop: the user's data folder. |
| `BI_DATABASE_URL` | SQLite file in the data folder | `postgresql+psycopg://user:password@host:5432/database` for PostgreSQL 14+. |
| `BI_PG_BIN` | — | Folder of `pg_dump` / `pg_restore` / `psql` if they are not on the PATH (PostgreSQL backups). |
| `BI_FRONTEND_DIST` | `frontend/dist` | Folder of the built interface. |

## Backups

| Variable | Default | Description |
|---|---|---|
| `BI_BACKUP_DAILY_AT` | `02:30` | Local time of the automatic daily backup while the server runs; empty to disable. |
| `BI_BACKUP_DIR` | `<data>/backups` | Where backups are written. |
| `BI_BACKUP_KEEP` | `30` | Scheduled and manual backups kept (older ones are deleted; backups taken before a migration or a restore are never deleted). |

## Accounts and sessions

| Variable | Default | Description |
|---|---|---|
| `BI_SESSION_HOURS` | `12` | Maximum length of a session (one shift). |
| `BI_SESSION_IDLE_MINUTES` | `120` | Sign-out after inactivity. |
| `BI_LOGIN_MAX_ATTEMPTS` | `5` | Failed sign-ins before the account is locked… |
| `BI_LOGIN_LOCK_MINUTES` | `15` | …for this many minutes (an administrator can unlock earlier). |
| `BI_PASSWORD_MIN_LENGTH` | `10` | Minimum password length. |
| `BI_ADMIN_PASSWORD` | — | Password of the first administrator created on an empty database. Without it a random password is generated and written to `<data>/initial-admin-password.txt`. Either way it must be changed at first sign-in. |

## Network and HTTPS (site server)

| Variable | Default | Description |
|---|---|---|
| `BI_HOST` | `127.0.0.1` | Listening address. `127.0.0.1` = this computer only; `0.0.0.0` = every network interface. |
| `BI_PORT` | `8000` (`8001` demo) | Listening port (`443` for HTTPS on its standard port). |
| `BI_TLS_CERT` / `BI_TLS_KEY` | — | PEM certificate (with chain) and private key: when both are set the server speaks HTTPS. |
| `BI_TLS_KEY_PASSWORD` | — | Password of an encrypted private key. |
| `BI_TLS_DIR` | `data/tls` | Where `manage make-cert` / `import-pfx` write certificates. |
| `BI_HTTP_REDIRECT_PORT` | `0` (off) | Extra plain-HTTP listener (e.g. `80`) that redirects to HTTPS. |
| `BI_PUBLIC_URL` | — | Address users type, e.g. `https://blasting.mine.local` (shown in Settings, accepted as host name). |
| `BI_ALLOWED_HOSTS` | — | Extra host names the server answers to (comma-separated); `*` disables the host check. |
| `BI_TRUSTED_PROXIES` | — | Address(es) of a reverse proxy allowed to set `X-Forwarded-*`. |
| `BI_COOKIE_SECURE` | automatic | Session cookie sent over HTTPS only. Automatic with built-in HTTPS; set `1` behind an HTTPS reverse proxy. |
| `BI_LOG_DIR` | `<data>/logs` | Server and access logs (rotated daily, 90 days kept). |

See [DEPLOYMENT.md](../DEPLOYMENT.md) for the complete site-server procedure.

## Special-purpose

| Variable | Used by | Description |
|---|---|---|
| `BI_ENV_FILE` | server | Path of the settings file to read instead of `server.env`. |
| `BI_NEW_PASSWORD` | `manage set-password` / `create-admin` | Password given without the interactive prompt (scripts). |
| `BI_PFX_PASSWORD` | `manage import-pfx` | Password of the `.pfx` file without the prompt. |
| `BI_DESKTOP_WINDOW` | desktop application | Set by the desktop application for its private server; see [DESKTOP.md](../DESKTOP.md). Ignored unless the server listens on the loopback address. |
| `BI_DESKTOP_HOME` | desktop application | Data folder of the desktop application (same as `--data-dir`). |
