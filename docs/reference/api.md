# HTTP API

Everything the interface does goes through a JSON API under `/api`, so other systems can read data from
Blasting Intelligence or feed it (for example a seismograph export job or a fleet-management system). The
running server publishes the complete, always up-to-date specification:

* **Interactive documentation** — `https://<server>/docs` (Swagger UI; try calls with your session)
* **OpenAPI 3 specification** — `https://<server>/openapi.json` (to generate clients)

The catalogue below is generated from that specification (`backend/tools/docs_reference.py`).

## Authentication

1. `POST /api/v1/auth/login` with `{"username": "...", "password": "..."}`. The answer sets an HttpOnly session
   cookie and also returns `token`.
2. Send the session with every request, either as the cookie or as `Authorization: Bearer <token>`.
3. With the cookie, every state-changing request (`POST`, `PUT`, `PATCH`, `DELETE`) must carry the header
   `X-Requested-With: XMLHttpRequest` (protection against cross-site requests). Bearer tokens do not need it.
4. `POST /api/v1/auth/logout` ends the session.

Sessions follow the same rules as in the interface: they end after `BI_SESSION_IDLE_MINUTES` without activity
or `BI_SESSION_HOURS` in total, and an account that must change its password can only call the password-change
endpoint. Calls are made **as the signed-in person**: the role's permissions apply and every change is written
to the audit trail with that account. For an integration, create a dedicated account with the smallest role
that does the job.

```bash
# Example: sign in, then list the blasts
TOKEN=$(curl -s https://blasting.mine.local/api/v1/auth/login \
  -H 'Content-Type: application/json' -d '{"username":"integration","password":"…"}' | jq -r .token)
curl -s https://blasting.mine.local/api/v1/blasts -H "Authorization: Bearer $TOKEN"
```

## Conventions

* JSON in and out; dates `YYYY-MM-DD`, date-times ISO 8601 in the site's local time.
* **Language** of messages and labels: `?lang=fr`, header `X-Lang: fr`, or `Accept-Language` (English default).
* **Errors**: HTTP status with `{"detail": "..."}` — `401` not signed in or session expired, `403` permission
  missing or password change required, `404` not found, `409` conflict with the record's state (for example a
  locked record), `422` validation error (the detail says which field and why).
* Files (reports, exports) are returned with `Content-Disposition`; uploads use `multipart/form-data`.
* `GET /api/health` (no session) answers `{"status": "ok", "version": "…"}` when the server and its database
  are working — for monitoring.

## Endpoints

<!-- generated:api -->
### Authentication

| Method | Path | Description |
|---|---|---|
| `POST` | `/api/v1/auth/change-password` | Change the signed-in user's password. |
| `POST` | `/api/v1/auth/login` | Sign in: sets the session cookie and returns a bearer token and the user. |
| `POST` | `/api/v1/auth/logout` | Sign out: ends the current session. |
| `GET` | `/api/v1/auth/me` | The signed-in user and their permissions. |
| `GET` | `/api/v1/meta` | Application name, version, mode, site and operational date (no sign-in required). |

### Users

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/auth/roles` | Roles and their permissions (administrators). |
| `GET` | `/api/v1/users` | User accounts with role, status, last sign-in and open sessions (administrators). |
| `POST` | `/api/v1/users` | Create a user account with a temporary password (administrators). |
| `PATCH` | `/api/v1/users/{uid}` | Change an account's details, role or active status, or unlock it (administrators). |
| `GET` | `/api/v1/users/{uid}/activity` | Recent audit-trail entries of an account (administrators). |
| `POST` | `/api/v1/users/{uid}/reset-password` | Set a temporary password for an account, to be changed at next sign-in (administrators). |

### System

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/health` | Monitoring probe (no sign-in, no data): 200 when the database answers, 503 otherwise. |
| `GET` | `/api/v1/alerts` | Current alerts with rule, severity and records concerned. |
| `GET` | `/api/v1/dashboard` | Operations Control Center data: KPIs (30 days), activities, pipeline, alerts and summaries. |
| `GET` | `/api/v1/kpis` | KPI values for a period with numerator, denominator, formula, target and status. |
| `GET` | `/api/v1/kpis/definitions` | KPI definitions (name, unit, formula). |
| `GET` | `/api/v1/kpis/series` | KPI series by day, week or month. |
| `PUT` | `/api/v1/kpis/targets/{key}` | Set a KPI target with its source (audited). |
| `GET` | `/api/v1/records` | Tables of the operational database with their columns and row counts. |
| `GET` | `/api/v1/records/{name}` | Rows of an operational database table (search, paging). |
| `GET` | `/api/v1/records/{name}/{rid}` | One row of an operational database table. |
| `PUT` | `/api/v1/settings/limits/{lid}` | Replace a reference limit with the value from authorized documentation. |
| `GET` | `/api/v1/system/backups` | List of backups (administrators). |
| `POST` | `/api/v1/system/backups` | Create a backup now (administrators). |
| `GET` | `/api/v1/system/status` | Database, schema version, backups and server access status (administrators). |

### Master data

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/masterdata` | Master-data record types and their fields. |
| `POST` | `/api/v1/masterdata/reference-limits/new` | Create a reference limit from an authorized document (source, owner, effective date). |
| `GET` | `/api/v1/masterdata/reference-limits/parameters` | Reference-limit parameters and their units. |
| `GET` | `/api/v1/masterdata/setup/status` | First-run checklist: what is still missing before the site can be operated. |
| `GET` | `/api/v1/masterdata/{key}` | Records of a master-data type. |
| `POST` | `/api/v1/masterdata/{key}` | Create a master-data record. |
| `GET` | `/api/v1/masterdata/{key}/options` | Active records as {id, label} for selection lists. |
| `PATCH` | `/api/v1/masterdata/{key}/{rid}` | Update or deactivate a master-data record. |
| `DELETE` | `/api/v1/masterdata/{key}/{rid}` | Delete a master-data record that nothing refers to. |
| `GET` | `/api/v1/masterdata/{key}/{rid}/usage` | Where a master-data record is used. |

### Operational records

| Method | Path | Description |
|---|---|---|
| `POST` | `/api/v1/ops/blasts` | Create a blast (status PLANNED) with the site's checkpoints and pre-blast checklist. |
| `DELETE` | `/api/v1/ops/blasts/{bid}` | Only a blast still PLANNED, with nothing recorded against it, can be deleted (e.g. created by mistake). |
| `POST` | `/api/v1/ops/blasts/{bid}/detonator-record` | Administrative issue record (lot, units, equipment tag, authorized persons, procedure reference) — nothing technical. |
| `POST` | `/api/v1/ops/deliveries` | Plan a product delivery. |
| `GET` | `/api/v1/ops/options` | Selection lists for the creation forms. |
| `POST` | `/api/v1/ops/patterns` | Create a drill pattern. |
| `GET` | `/api/v1/ops/patterns/holes-template.csv` | Template of the drillhole design CSV. |
| `DELETE` | `/api/v1/ops/patterns/{pid}` | Delete a pattern not used by a blast and without measurements. |
| `POST` | `/api/v1/ops/patterns/{pid}/drilled` | Record that a pattern has been drilled. |
| `POST` | `/api/v1/ops/patterns/{pid}/holes/import` | Imports the approved drillhole design (from the design software). dry_run=true validates only. |
| `POST` | `/api/v1/ops/patterns/{pid}/loading-references` | Reference to the approved loading document. The content of that document is never entered or calculated here. |
| `POST` | `/api/v1/ops/schedule-items/{iid}/cancel` | Cancel an activity with a reason. |
| `GET` | `/api/v1/ops/templates` | The site's record templates. |
| `PUT` | `/api/v1/ops/templates/{name}` | Replace a record template (source document required). |
| `POST` | `/api/v1/ops/work-orders` | Create a work order. |
| `PATCH` | `/api/v1/ops/work-orders/{wid}` | Update a work order: status, dates, references, tonnes (cancelling needs a reason). |
| `POST` | `/api/v1/ops/work-orders/{wid}/schedule-items` | Add an activity to a work order. |
| `POST` | `/api/v1/ops/work-orders/{wid}/standard-schedule` | Creates the site's standard activity sequence around the blast date (template in Settings). |

### Attachments

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/attachments` | Evidence files attached to a record (including voided ones). |
| `POST` | `/api/v1/attachments` | Attach an evidence file to a record (type checked from the content; SHA-256 recorded). |
| `GET` | `/api/v1/attachments/counts` | Number of valid attachments per record, for badges in lists. |
| `GET` | `/api/v1/attachments/types` | Accepted evidence file types and the maximum size. |
| `GET` | `/api/v1/attachments/{aid}/file` | Download an evidence file (fingerprint checked; ?inline=true to display images and PDF). |
| `POST` | `/api/v1/attachments/{aid}/void` | Void an evidence file with a reason (uploader within 24 h, or an administrator). Files are never deleted. |

### 3D scanning

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/surveys` | 3D surveys. |
| `POST` | `/api/v1/surveys/import` | Import a point cloud (XYZ/CSV/TXT, PLY, LAS/LAZ; up to 200 MB; no registration applied). |
| `GET` | `/api/v1/surveys/{sid}` | A survey with its metadata and quality status. |
| `POST` | `/api/v1/surveys/{sid}/comparisons` | Store a survey comparison (requires FACE_TOL). |
| `GET` | `/api/v1/surveys/{sid}/export` | Export a survey as PLY, LAS, XYZ, CSV or OBJ. |
| `GET` | `/api/v1/surveys/{sid}/front-row` | Distance from the surveyed face to each front-row hole, flagged against FRONT_DIST_MIN / TOE_DIST_MAX. |
| `GET` | `/api/v1/surveys/{sid}/holes` | Planned holes of the pattern linked to a survey. |
| `GET` | `/api/v1/surveys/{sid}/mesh` | Surface mesh of a survey. |
| `GET` | `/api/v1/surveys/{sid}/points` | Point cloud of a survey (binary), optionally with deviation from a reference. |
| `PATCH` | `/api/v1/surveys/{sid}/quality` | Record the quality review of a survey (REJECTED needs a reason). |
| `GET` | `/api/v1/surveys/{sid}/section` | Vertical section of a survey and of its reference. |
| `GET` | `/api/v1/surveys/{sid}/stats` | Deviation statistics and histogram against a reference. |

### Drillhole verification

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/drillholes/holes/{hid}` | A hole with its design and measurement history. |
| `POST` | `/api/v1/drillholes/holes/{hid}/measurements` | Record a hole measurement; returns the classification and its reasons. Refused until tolerances are configured. |
| `POST` | `/api/v1/drillholes/measurements/{mid}/engineering-acceptance` | Records an acceptance decision taken by a qualified engineer outside the software. |
| `GET` | `/api/v1/drillholes/outstanding` | Holes still to verify for upcoming blasts. |
| `GET` | `/api/v1/drillholes/patterns` | Drill patterns with verification progress. |
| `GET` | `/api/v1/drillholes/patterns/{pid}` | A pattern with its holes, latest measurements, statistics and loading references. |
| `POST` | `/api/v1/drillholes/patterns/{pid}/capa` | Open a corrective action linked to a pattern. |
| `GET` | `/api/v1/drillholes/patterns/{pid}/export.csv` | Hole register of a pattern (CSV). |
| `GET` | `/api/v1/drillholes/tolerances` | Drillhole tolerances in force (DEPTH_TOL, DEVIATION_TOL) and their source. |
| `GET` | `/api/v1/drillholes/trend` | Weekly drillhole deviation trend. |

### Product laboratory

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/lab/batches/{code}` | Traceability of a product batch: tests, results and non-conformances. |
| `PATCH` | `/api/v1/lab/nonconformances/{nid}` | Record the disposition of a non-conformance and close it. |
| `GET` | `/api/v1/lab/summary` | Laboratory overview: results by type, calibration status, non-conformances, batches on hold. |
| `GET` | `/api/v1/lab/tests` | Laboratory tests (filters: test type, product, result). |
| `POST` | `/api/v1/lab/tests` | Record a test; evaluated against the configured limit only with a valid calibration. A failure opens a non-conformance. |
| `GET` | `/api/v1/lab/trend` | History of a test type for a product, with the configured limit. |

### Vibration monitoring

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/vibration/events` | Vibration events (filters: station, data quality, compliance). |
| `GET` | `/api/v1/vibration/events/{eid}` | A vibration event with its components. |
| `PATCH` | `/api/v1/vibration/events/{eid}/quality` | Set the data quality of an event with a note; compliance is re-evaluated. |
| `GET` | `/api/v1/vibration/events/{eid}/waveform` | SIMULATED three-component particle-velocity waveform consistent with the stored peaks. |
| `POST` | `/api/v1/vibration/import` | Import vibration events from CSV (?dry_run=true to validate only). |
| `GET` | `/api/v1/vibration/import/sample.csv` | Sample vibration import CSV. |
| `GET` | `/api/v1/vibration/report.csv` | Vibration monitoring report (CSV). |
| `GET` | `/api/v1/vibration/stations` | Monitoring stations with maximum PPV, percentage of reference and trend. |

### Blasting operations & detonator traceability

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/blasts` | Blasts with status, next status and checkpoint progress (status board). |
| `GET` | `/api/v1/blasts/{bid}` | A blast with its checkpoints, checklist, inventory, linked records, history and unmet requirements. |
| `POST` | `/api/v1/blasts/{bid}/inventory` | Administrative reconciliation entry (quantities as recorded on site documents). |
| `POST` | `/api/v1/blasts/{bid}/transition` | Move a blast to its next status; refused with the list of unmet requirements. AUTHORIZED records an external authorization. |
| `PATCH` | `/api/v1/checklist-items/{iid}` | Answer a pre-blast checklist item (YES / NO / NA; NO needs a comment). |
| `POST` | `/api/v1/checkpoints/{cid}/complete` | Mark a blast checkpoint done, with an evidence reference. |
| `GET` | `/api/v1/detonators` | Detonator traceability records (administrative). |
| `PATCH` | `/api/v1/detonators/{did}` | Record units used and returned and the inspection; a difference opens a traceability exception. |
| `GET` | `/api/v1/detonators/{did}/audit` | Audit trail of a detonator traceability record. |
| `POST` | `/api/v1/detonators/{did}/verify` | Verify the detonator documentation; refused while units are unreconciled or an exception is open. |
| `POST` | `/api/v1/inspections/{iid}/complete` | Complete a pre-blast verification checklist. |
| `POST` | `/api/v1/traceability-exceptions/{xid}/close` | Close a traceability exception with its resolution. |

### Safety & QSSE

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/safety/capa` | Corrective and preventive actions. |
| `POST` | `/api/v1/safety/capa/{cid}/close` | Close a corrective or preventive action with closure evidence. |
| `GET` | `/api/v1/safety/inspections` | Inspections and their checklists. |
| `GET` | `/api/v1/safety/observations` | Safety observations. |
| `POST` | `/api/v1/safety/observations` | Record a safety observation; HIGH or CRITICAL risk opens a corrective action. |
| `POST` | `/api/v1/safety/observations/{oid}/close` | Close an observation with closure evidence. |
| `GET` | `/api/v1/safety/risk-matrix` | The risk matrix and its thresholds. |
| `PUT` | `/api/v1/safety/risk-matrix` | Set the risk matrix thresholds (source document required). |
| `GET` | `/api/v1/safety/summary` | Safety overview: open observations by risk, open and overdue actions, overdue inspections, training status. |
| `GET` | `/api/v1/safety/training` | Training records with expiry status. |

### Production planning

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/planning/delays` | Delay events and the delay Pareto. |
| `GET` | `/api/v1/planning/deliveries` | Deliveries. |
| `POST` | `/api/v1/planning/deliveries/{did}/receive` | Record the reception of a delivery. |
| `POST` | `/api/v1/planning/items/{iid}/complete` | Mark an activity done. |
| `POST` | `/api/v1/planning/items/{iid}/reschedule` | Move an activity to a new date with a cause category (kept in the schedule change log). |
| `GET` | `/api/v1/planning/production` | Weekly forecast vs actual blasted tonnes (engineering forecast vs post-blast survey). |
| `GET` | `/api/v1/planning/schedule` | Activities in a date range (calendar and Gantt). |
| `GET` | `/api/v1/planning/work-orders` | Work orders with forecast and actual tonnes. |

### Post-blast analysis

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/postblast/compare` | Collected data of 2 to 4 blasts side by side. |
| `GET` | `/api/v1/postblast/reviews` | Post-blast reviews with stage, due date and overdue flag. |
| `GET` | `/api/v1/postblast/reviews/{blast_id}` | A post-blast review with the data collected automatically and the unmet requirements. |
| `PATCH` | `/api/v1/postblast/reviews/{blast_id}` | Save the analysis fields of a review. |
| `POST` | `/api/v1/postblast/reviews/{blast_id}/advance` | Move a review to its next stage; refused with the list of unmet requirements. |
| `POST` | `/api/v1/postblast/reviews/{blast_id}/engineering-review` | Record the engineering review of an improvement proposal. |

### Reports

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/reports` | Available reports and their parameters. |
| `GET` | `/api/v1/reports/{key}.csv` | Generate a report as CSV. |
| `GET` | `/api/v1/reports/{key}.pdf` | Generate a report as PDF. |
<!-- /generated:api -->
