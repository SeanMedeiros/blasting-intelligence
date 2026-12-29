<p align="center">
  <img src="docs/media/logo.svg" alt="Blasting Intelligence logo" width="120" height="120">
</p>

<h1 align="center">Blasting Intelligence</h1>

<p align="center"><strong>Integrated drilling, blasting, 3D scanning and technical performance platform.</strong></p>

<p align="center">
  <a href="https://github.com/SeanMedeiros/blasting-intelligence/actions/workflows/ci.yml"><img src="https://github.com/SeanMedeiros/blasting-intelligence/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/SeanMedeiros/blasting-intelligence/actions/workflows/desktop.yml"><img src="https://github.com/SeanMedeiros/blasting-intelligence/actions/workflows/desktop.yml/badge.svg" alt="Desktop"></a>
  <a href="https://github.com/SeanMedeiros/blasting-intelligence/releases/latest"><img src="https://img.shields.io/github/v/release/SeanMedeiros/blasting-intelligence" alt="Release"></a>
  <a href="https://doi.org/10.5281/zenodo.25692388"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25692388.svg" alt="DOI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
  <img src="https://img.shields.io/badge/i18n-English%20%7C%20Fran%C3%A7ais-orange" alt="EN / FR">
</p>

Blasting Intelligence keeps the technical records of drilling and blasting services in one place — planning,
3D face surveys, drillhole verification, the blast workflow, explosives product QA/QC, vibration monitoring,
detonator traceability, safety and QSSE, post-blast analysis — checks them against the site's own references,
and turns them into KPIs and reports. It runs as a **desktop application** (Windows, macOS, Linux) or as a
**site server** reached over HTTPS from a browser, in English and French.

![Operations Control Center](docs/media/modules/dashboard.jpg)

> [!IMPORTANT]
> Blasting Intelligence **documents, tracks and analyses**. It never calculates explosive loads, issues loading or
> firing instructions, authorizes a blast or declares an area clear, and it contains no technical or regulatory
> limit: every tolerance, specification and reference value is entered by the site from its authorized
> documents. Engineering and safety decisions stay with qualified people. [Scope](docs/CONCEPTS.md#scope)

## Quick start

| | How | Guide |
|---|---|---|
| **One computer** | Download the installer for your system from the [latest release](https://github.com/SeanMedeiros/blasting-intelligence/releases/latest) — Windows `.exe`, macOS `.dmg` (Apple silicon or Intel), Linux `.AppImage` — and open it. | [Desktop application](docs/DESKTOP.md) |
| **Several users, one database** | Install the site server on a Windows computer (`setup.bat`, `start.bat`), then make it reachable over HTTPS. | [Installation](docs/INSTALLATION.md) · [Deployment](docs/DEPLOYMENT.md) |
| **Try it first** | Open the **Demonstration**: a fictional mine with months of records (accounts in the [user guide](docs/user-guide/README.md#demonstration-accounts)). | [Getting started](docs/GETTING_STARTED.md) |

Runs fully offline. SQLite by default (nothing to install), PostgreSQL 14+ for a shared server.

## Modules

| | Module | What it does |
|---|---|---|
| 01 | [Operations Control Center](docs/user-guide/01-dashboard.md) | Daily status, 13 KPIs with their formulas, explainable alerts, blast pipeline |
| 02 | [Production Planning](docs/user-guide/02-production-planning.md) | Work orders, calendar and Gantt, forecast vs actual, deliveries, delays and schedule changes with causes |
| 03 | [3D Scanning](docs/user-guide/03-3d-scanning.md) | Point clouds and meshes, deviation from the design face or between surveys, sections, front-row distance; LAS/PLY/XYZ/CSV/OBJ |
| 04 | [Drillhole Verification](docs/user-guide/04-drillhole-verification.md) | Design import, planned vs measured holes, classification against the approved tolerances, engineering acceptance |
| 05 | [Blasting Operations](docs/user-guide/05-blasting-operations.md) | Eight-status workflow with enforced preconditions, checkpoints, pre-blast checklist, inventory reconciliation |
| 06 | [Product Laboratory](docs/user-guide/06-product-laboratory.md) | Viscosity, density, VOD, flowability, NOx; calibration control, non-conformances, batch traceability |
| 07 | [Vibration Monitoring](docs/user-guide/07-vibration-monitoring.md) | PPV and frequency by station, data quality, compliance against configured references, CSV import |
| 08 | [Detonator Traceability](docs/user-guide/08-detonator-traceability.md) | Administrative lot and unit reconciliation, exceptions, verification, audit trail |
| 09 | [Safety & QSSE](docs/user-guide/09-safety-qsse.md) | Observations, configurable risk matrix, corrective actions with closure evidence, inspections, training |
| 10 | [Post-Blast Analysis](docs/user-guide/10-post-blast-analysis.md) | Six-stage review with automatic data collection, engineering review, blast comparison |
| 11 | [KPI Intelligence](docs/user-guide/11-kpi-intelligence.md) | Monthly indicators against targets, trends, monthly report |
| 12 | [Reports](docs/user-guide/12-reports.md) | Eight PDF/CSV reports, operational database browser |
| 13 | [Settings](docs/user-guide/13-settings.md) | Reference limits from authorized documents, record templates, server, database and backups |
| 14 | [Master Data](docs/user-guide/14-master-data.md) | Site, areas, benches, people, equipment, instruments, calibrations, stations, product batches |
| 15 | [Users & Access](docs/user-guide/15-users-access.md) | Personal accounts, five roles, sessions, lock-out |

| 3D free-face profiling | Blast workflow |
|---|---|
| ![3D scanning](docs/media/modules/scanning.jpg) | ![Blasting operations](docs/media/modules/blasting-detail.jpg) |
| **Drillhole verification** | **Vibration monitoring** |
| ![Drillhole verification](docs/media/modules/drillholes.jpg) | ![Vibration](docs/media/modules/vibration-station.jpg) |

<sub>Screenshots of the built-in demonstration: a fictional mine, simulated data.</sub>

## Built for traceability

- **Personal accounts and five roles**; every change, sign-in and status transition goes to a permanent audit trail.
- **Nothing invented**: comparisons are made only against limits entered with their source document; without a
  limit, the result is *Not evaluated* and the screen says so.
- **Explainable figures**: every KPI opens to its formula and counts; every alert shows its rule and records.
- **Evidence files** checked by content, fingerprinted (SHA-256), never deleted, included in backups.
- **Daily verified backups**, versioned schema migrations with a backup first, restore in one command.
- **HTTPS** with an internal certificate authority or the company's certificate; host, origin and security-header
  protections; an [HTTP API](docs/reference/api.md) with an OpenAPI specification.

## Documentation

The complete documentation is in [`docs/`](docs/README.md):

- **Start** — [Getting started](docs/GETTING_STARTED.md) · [Concepts](docs/CONCEPTS.md) · [Blast lifecycle](docs/BLAST_LIFECYCLE.md) · [FAQ](docs/FAQ.md)
- **Use** — [User guide](docs/user-guide/README.md), one page per module
- **Install and run** — [Desktop](docs/DESKTOP.md) · [Installation](docs/INSTALLATION.md) · [Deployment](docs/DEPLOYMENT.md) · [Configuration](docs/reference/configuration.md)
- **Reference** — [Permissions](docs/reference/permissions.md) · [KPIs](docs/reference/kpis.md) · [Alerts](docs/reference/alerts.md) · [Reference limits](docs/reference/reference-limits.md) · [Import formats](docs/reference/import-formats.md) · [Reports](docs/reference/reports.md) · [HTTP API](docs/reference/api.md) · [Glossary](docs/reference/glossary.md)
- **Project** — [Architecture](docs/ARCHITECTURE.md) · [Testing report](docs/TESTING_REPORT.md) · [Roadmap](docs/ROADMAP.md) · [Changelog](CHANGELOG.md)

## Development

```bash
cd backend && pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000   # API + pre-built interface
python -m pytest -q                                   # backend tests (temporary SQLite)
cd ../frontend && npm ci && npm run dev               # interface with hot reload, http://localhost:5173
```

Stack: Python (FastAPI, SQLAlchemy, Alembic, NumPy/SciPy, ReportLab), React + TypeScript (Vite, Tailwind,
Three.js), SQLite or PostgreSQL; desktop packaging with pywebview and PyInstaller. See
[CONTRIBUTING.md](CONTRIBUTING.md) and [Architecture](docs/ARCHITECTURE.md).

## Citation

If you use Blasting Intelligence in your work, please cite it — see [CITATION.cff](CITATION.cff) (GitHub: *Cite
this repository*). Archived on Zenodo: [doi:10.5281/zenodo.25692388](https://doi.org/10.5281/zenodo.25692388)
(all versions, resolves to the latest); each release also has its own DOI, e.g. v0.10.2
[doi:10.5281/zenodo.25692387](https://doi.org/10.5281/zenodo.25692387).

## Licence

Apache License 2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE). The pre-built interface bundles open-source
packages listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); the desktop packages also include Python and
the Python libraries, with their licence texts in their `licenses/` folder (Qt for Python under the LGPL-3.0 on
Linux). Security reports: [SECURITY.md](SECURITY.md). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).

> **Disclaimer.** Blasting Intelligence is a documentation and analysis tool. It does not replace the site's
> blasting procedures, permits, qualified blasters or engineering judgement, and it is provided "as is" without
> warranty (see LICENSE). All data shown in the demonstration mode is fictional.
