# KPI definitions

Blasting Intelligence calculates **13 performance indicators** from the records themselves — nothing is typed
in by hand. Every value on screen can be opened to show its formula, numerator and denominator, so anyone can
check how a figure was obtained. The definitions below are generated from `backend/app/services/kpis.py`.

> [!NOTE]
> These are the indicators built into the software. They are not presented as indicators defined by any
> particular company, client or regulator. **Targets are configured by the site** (KPI Intelligence → ✎, with
> a source document) and no target is assumed: an indicator without a target is shown as *No target set*.

## Indicators

<!-- generated:kpis -->
| # | Indicator | Unit | Calculation | Better when |
|---|---|---|---|---|
| 1 | **Schedule adherence** (`schedule_adherence`) | % | Activities completed on their planned date ÷ activities planned in the period (planned date ≤ today) | Higher |
| 2 | **Operational activity completion** (`activity_completion`) | % | Activities with status DONE ÷ activities planned in the period (planned date ≤ today) | Higher |
| 3 | **Drillhole inspection compliance** (`drillhole_inspection_compliance`) | % | Holes with at least one recorded measurement ÷ holes in patterns of blasts fired in the period | Higher |
| 4 | **Drillhole deviation rate** (`drillhole_deviation_rate`) | % | Holes whose latest measurement is not WITHIN_TOLERANCE ÷ holes measured in the period | Lower |
| 5 | **3D survey completion** (`survey_completion`) | % | Blasts fired in the period with an ACCEPTED pre-blast face profile AND a post-blast survey ÷ blasts fired | Higher |
| 6 | **Product QA/QC compliance** (`product_qaqc_compliance`) | % | Tests with result PASS ÷ tests evaluated (VALID data quality, PASS or FAIL) in the period | Higher |
| 7 | **Laboratory testing completion** (`lab_testing_completion`) | % | Required tests performed with valid calibration ÷ required tests (site sampling plan — per batch: *tests in the plan for each batch*; per blast fired: *tests in the plan for each blast*) | Higher |
| 8 | **Vibration monitoring compliance** (`vibration_monitoring_compliance`) | % | Blasts fired with a VALID record at every receptor station ÷ blasts fired in the period | Higher |
| 9 | **Post-blast report completion** (`post_blast_report_completion`) | % | Post-blast reviews completed on or before their due date ÷ reviews due in the period (due date ≤ today) | Higher |
| 10 | **Corrective action closure rate** (`capa_closure_rate`) | % | Corrective/preventive actions closed on or before due date ÷ actions due in the period (due date ≤ today) | Higher |
| 11 | **Equipment availability** (`equipment_availability`) | % | (Calendar hours − recorded downtime hours) ÷ calendar hours, all equipment, period up to today | Higher |
| 12 | **Operational downtime** (`operational_downtime_h`) | h | Sum of recorded operational delay hours in the period | Lower |
| 13 | **Documentation completeness** (`documentation_completeness`) | % | Required blast checkpoints completed ÷ required checkpoints, for blasts fired in the period | Higher |
<!-- /generated:kpis -->

## Period and "today"

* The period is the selected day, week or month (KPI Intelligence) or the **last 30 days** (dashboard tiles).
* Items dated after **today** are excluded, so a month in progress is measured up to today only. "Today" is the
  date in the site time zone (`BI_TIMEZONE`), or the fixed demonstration date in demo mode.
* Cancelled activities are excluded from the schedule indicators.
* "Blasts fired in the period" are blasts whose firing time (recorded when the blast moves to *In progress*)
  falls in the period.

## Status against target

| Status | Rule |
|---|---|
| **On target** | Value ≥ target (indicators where higher is better) or ≤ target (deviation rate, downtime). |
| **Near target** | Not on target, but within 5 % of the target value (± 1 when the target is 0). |
| **Off target** | Neither of the above. |
| **No data** | No target set, or nothing to measure in the period (denominator 0). |

## Notes on individual indicators

* **Drillhole deviation rate** uses the *latest* measurement of each hole measured in the period. A hole
  accepted by an engineer (status *Accepted by engineer*) still counts as a deviation: the acceptance documents
  the decision, it does not change what was measured.
* **3D survey completion** requires, for each blast fired, an *Accepted* pre-blast face profile (survey type
  `FACE_PROFILE` or `PRE_BLAST`) **and** a post-blast survey that is not *Rejected*.
* **Product QA/QC compliance** counts only tests with *Valid* data quality and an evaluated result. A test made
  with an instrument whose calibration had expired is set to *Questionable* and is not evaluated
  (see [Product Laboratory](../user-guide/06-product-laboratory.md)).
* **Laboratory testing completion** follows the site **sampling plan** (Settings → Record templates →
  Laboratory sampling plan): which tests each product batch produced in the period requires, and which tests
  each blast fired requires. A required test counts as done only if it has a value and was made with a valid
  calibration.
* **Vibration monitoring compliance** requires a *Valid* record at **every** monitoring station of type
  *Receptor* for each blast fired.
* **Equipment availability** uses calendar hours of all equipment in Master Data and the downtime recorded
  against each item (overlapping part of each downtime only). Downtime records cannot yet be entered from the
  interface in this version, so on a new site this indicator stays at 100 % (see the [roadmap](../ROADMAP.md)).
* **Operational downtime** is the sum of the delay hours recorded in Production Planning; its *denominator*
  column shows the number of delay events.
* **Documentation completeness** counts the *required* blast checkpoints of blasts fired in the period.

## Where indicators appear

* **Dashboard** — tiles for the last 30 days with sparkline; click a tile for the calculation.
* **KPI Intelligence** — monthly table with target, previous month and difference; daily, weekly or monthly
  trends; target editing.
* **Monthly KPI report** — PDF or CSV (KPI Intelligence or Reports).

In demonstration mode every indicator is labelled *demonstration KPI* and the targets are placeholders.
