# Blasting Intelligence documentation

Documentation for version 0.10. Start with **[Getting started](GETTING_STARTED.md)**.

## For everyone

| Document | Content |
|---|---|
| [Getting started](GETTING_STARTED.md) | Choose desktop or server, a 10-minute tour of the demonstration, first steps on a real site |
| [Concepts](CONCEPTS.md) | Scope, production vs demonstration, dates, accounts, audit trail, limits, evidence files, languages |
| [Blast lifecycle](BLAST_LIFECYCLE.md) | The end-to-end process and the conditions checked at each status |
| [FAQ](FAQ.md) | Common questions and troubleshooting |

## Users — the user guide

| # | Module | # | Module |
|---|---|---|---|
| 01 | [Dashboard](user-guide/01-dashboard.md) | 09 | [Safety & QSSE](user-guide/09-safety-qsse.md) |
| 02 | [Production Planning](user-guide/02-production-planning.md) | 10 | [Post-Blast Analysis](user-guide/10-post-blast-analysis.md) |
| 03 | [3D Scanning](user-guide/03-3d-scanning.md) | 11 | [KPI Intelligence](user-guide/11-kpi-intelligence.md) |
| 04 | [Drillhole Verification](user-guide/04-drillhole-verification.md) | 12 | [Reports](user-guide/12-reports.md) |
| 05 | [Blasting Operations](user-guide/05-blasting-operations.md) | 13 | [Settings](user-guide/13-settings.md) |
| 06 | [Product Laboratory](user-guide/06-product-laboratory.md) | 14 | [Master Data](user-guide/14-master-data.md) |
| 07 | [Vibration Monitoring](user-guide/07-vibration-monitoring.md) | 15 | [Users & Access](user-guide/15-users-access.md) |
| 08 | [Detonator Traceability](user-guide/08-detonator-traceability.md) | | [Working in the interface](user-guide/README.md#working-in-the-interface) |

## Administrators

| Document | Content |
|---|---|
| [Desktop application](DESKTOP.md) | Install on Windows, macOS, Linux; data folder, settings, command line |
| [Installation (site server)](INSTALLATION.md) | Windows installation, modes, accounts, backups and restore, PostgreSQL, troubleshooting |
| [Deployment](DEPLOYMENT.md) | Network access over HTTPS: certificate, `server.env`, background service, firewall, reverse proxy, acceptance check |
| [Configuration reference](reference/configuration.md) | Every `BI_` setting with its default |
| [Security policy](../SECURITY.md) | How to report a vulnerability; security design |

## Reference

| Document | Content |
|---|---|
| [Roles and permissions](reference/permissions.md) | The five roles and the permission matrix |
| [KPI definitions](reference/kpis.md) | The 13 indicators, formulas, periods, target status |
| [Alerts](reference/alerts.md) | Every dashboard alert and its rule |
| [Reference limits](reference/reference-limits.md) | Parameters, scopes, where each limit is used |
| [Import and export formats](reference/import-formats.md) | Drillhole design CSV, vibration CSV, point clouds, evidence files |
| [Reports](reference/reports.md) | The eight PDF/CSV reports and their sections |
| [HTTP API](reference/api.md) | Authentication, conventions and the endpoint catalogue |
| [Glossary](reference/glossary.md) | Domain terms and status values, English and French |

## Developers and project

| Document | Content |
|---|---|
| [Architecture](ARCHITECTURE.md) | Components, data model, enforced rules, 3D processing, KPI engine |
| [Contributing](../CONTRIBUTING.md) | Development setup, tests, conventions |
| [Testing report](TESTING_REPORT.md) | Test suites and results |
| [Roadmap](ROADMAP.md) | Delivered phases, next candidates, known limitations |
| [Changelog](../CHANGELOG.md) | Release history |

## Conventions

* Screens are shown with the built-in demonstration (fictional site, simulated data).
* Menu paths are written **Module → Tab → Button**. Settings are written `BI_NAME`.
* Reference pages generated from the code name the source file they come from, so they can be checked against
  the version in use.
