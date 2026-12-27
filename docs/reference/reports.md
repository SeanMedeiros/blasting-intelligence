# Reports

Eight reports are generated on demand from the database, as **PDF** (formatted, with header, page numbers and
the name of the person who produced it) or **CSV** (the same data for spreadsheets). They are produced in the
language chosen by the user (English or French, with French number formats in French), and are marked
*DEMONSTRATION DATA — FICTIONAL SITE* in demonstration mode.

Open them from **Reports → Report generator**, or from the module concerned (blast, KPI month, survey…).

| Report | Parameters | Sections |
|---|---|---|
| **Daily operational report** | Day | Summary (activities completed, measurements outside tolerance, tests out of specification, vibration records above reference, safety observations, equipment unavailable) · Planned activities · Blast pipeline · Deliveries · Open alerts |
| **Blasting activity report** | Blast | Identification (work order, pattern, supervisor, blaster, equipment, firing time, external authorization) · Quality checkpoints · Product inventory reconciliation (administrative) · Verification and monitoring · Post-blast review · Status history |
| **3D survey report** | Survey | Survey identification and quality · Geometric deviation against the reference (statistics, histogram, section) · Front-row distance to the free face (geometric measurement) |
| **Drillhole verification report** | Drill pattern | Summary · Approved loading parameters (document reference only) · Hole register (planned vs measured, status, reasons) · Corrective actions |
| **Product laboratory report** | Period | Summary · Out-of-specification and not-evaluated results · Instrument calibration status · Non-conformances |
| **Vibration monitoring report** | Period | Summary · Station summary · Monitoring records |
| **QA/QC report** | Period | Quality indicators · Data quality · Detected issues |
| **Monthly KPI report** | Month | Summary · Indicators (actual, target, previous month, status) · Calculation methods |

Other exports:

* **Vibration Monitoring → Monitoring report (CSV)** — events of the selected station(s).
* **Drillhole Verification → CSV** — the hole register of the selected pattern.
* **3D Scanning → Export** — point clouds and meshes ([formats](import-formats.md#point-clouds-3d-surveys)).
* **Reports → Operational database** — any table, current page, CSV.

> [!NOTE]
> Narrative sentences in reports (summaries, the monthly KPI comments) are drafted by fixed rules from the
> data. They are drafts to be checked by the person who issues the report; they do not contain engineering
> recommendations.

CSV files are UTF-8 (with a byte-order mark, so Excel opens accents correctly), one header row and one row per
record. In demonstration mode the first line is `# DEMONSTRATION DATA - FICTIONAL SITE`. Column names are
technical codes in both languages so that spreadsheets and scripts keep working whatever language the report was
produced in.
