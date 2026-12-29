# Frequently asked questions

## About the software

**Does Blasting Intelligence design blasts or calculate explosive loads?**
No. It documents, tracks and analyses. It never calculates quantities, loading, stemming, timing or firing
sequences, and it keeps only the *reference* of approved loading documents. See [Concepts → Scope](CONCEPTS.md#scope).

**Can the software authorize a blast?**
No. The *Authorized* status records an authorization issued outside the software, under the site's procedure:
its reference, who issued it and their role. See [Blast lifecycle](BLAST_LIFECYCLE.md).

**Where do the tolerances and specification limits come from?**
From the site. Nothing is built in: each limit is entered in *Settings* from an authorized document (product data
sheet, approved design, permit), with that document as its source. See [Reference limits](reference/reference-limits.md).

**Are the KPIs an industry or company standard?**
No. They are the 13 indicators built into the software, each with a published formula. Targets are set by the
site. See [KPI definitions](reference/kpis.md).

**Is the demonstration data real?**
No. *Lac-Boréal Mine* is a fictional site; every screen and report of the demonstration is marked
*DEMONSTRATION DATA — FICTIONAL SITE*, and its limits are labelled *DEMO PLACEHOLDER*.

**Which languages are available?**
English and French (Québec terminology), per user. See [Concepts → Languages](CONCEPTS.md#languages).

## Installation and operation

**Desktop application or site server?**
One computer → [desktop application](DESKTOP.md). Several people sharing a database → [site server](INSTALLATION.md)
with [HTTPS deployment](DEPLOYMENT.md). See [Getting started](GETTING_STARTED.md#1-choose-how-to-run-it).

**Does it need internet?**
No. Once installed it runs fully offline. The site server needs internet only once, for `setup.bat`.

**Which database?**
SQLite (a file, nothing to install) by default; PostgreSQL 14+ for a shared server. See
[INSTALLATION.md → PostgreSQL](INSTALLATION.md#using-postgresql-shared-server).

**How are backups made?**
Automatically every day at 02:30 while the application runs, and on demand (*Settings → Database & backups*,
`backup.bat`). Backups include the evidence files and 3D surveys. Copy them to another disk regularly. See
[INSTALLATION.md → Backups and restore](INSTALLATION.md#backups-and-restore).

**How do I upgrade?**
Install the new version over the old one (desktop), or replace the program files and run `setup.bat` (server).
The database is migrated automatically at the next start, after a backup. See [CHANGELOG.md](../CHANGELOG.md).

**Can it connect to our other systems?**
Yes, through the [HTTP API](reference/api.md) (JSON, OpenAPI specification at `/openapi.json`), and through the CSV
imports for drillhole designs and vibration events ([formats](reference/import-formats.md)).

## Troubleshooting

**I forgot my password.** Ask an administrator to reset it (*Users & Access*). Locked out after failed attempts:
wait 15 minutes or ask an administrator to unlock the account.

**The administrator password is lost.** On the server, from `backend\` with the virtual environment active:
`python -m app.manage set-password admin`.

**"Drillhole tolerances are not configured."** Add `DEPTH_TOL` and `DEVIATION_TOL` in *Settings → Reference
limits* from the approved design document.

**A laboratory result says *Not evaluated*.** Either the instrument's calibration was not valid on the test date,
the data quality is not *Valid*, or no specification is configured for that product and test. The reason is shown
with the result.

**A vibration import line is rejected.** The error gives the row and the reason — unknown station, station without
a seismograph, value out of range, PPV not equal to the largest component, duplicate event. Fix the file and
validate again.

**The 3D view shows a message instead of the face.** The computer cannot start WebGL (graphics driver, virtual
machine or remote desktop). Update the graphics driver or use another computer; statistics, sections and exports
still work.

**Windows or macOS warns that the program is not signed.** Expected for now — see
[DESKTOP.md → First start of an unsigned program](DESKTOP.md#download-and-install).

More: [INSTALLATION.md → Troubleshooting](INSTALLATION.md#troubleshooting) ·
[DEPLOYMENT.md](DEPLOYMENT.md) · [open an issue](https://github.com/SeanMedeiros/blasting-intelligence/issues).
