# 04 · Drillhole Verification

Compares each drilled hole with the approved design, classifies it against the tolerances of the approved
design, and documents what was done about holes out of tolerance.

![Drillhole Verification](../media/modules/drillholes.jpg)

## Before the first measurement

Measurements are **refused** until the drillhole tolerances are configured in *Settings → Reference limits*:
`DEPTH_TOL` (allowed depth difference, minimum and maximum, in m) and `DEVIATION_TOL` (maximum toe deviation, in
m), taken from the approved design document. A banner says so while they are missing. The software never
assumes a tolerance.

## Setting up a pattern

1. **New pattern** — bench, hole diameter, approved design document and who approved it.
2. **Import drillhole design** — the CSV exported from the design software, one line per hole (`hole_code, x,
   y, z, depth_m`, optional `dip_deg, azimuth_deg, row, col`). **Validate only** lists every error with its line;
   nothing is stored until **Import**. The design can be replaced until the first measurement.
   → [Format](../reference/import-formats.md#drillhole-design-csv)
3. **Record drilling completed** (date) — required before the blast can enter *In preparation*.
4. **Add approved loading reference** — stores the **reference and revision** of the approved loading document
   only, never its content. The software does not calculate or prescribe loading.

A pattern can be deleted while no blast uses it and no measurement is recorded.

## Plan view and measurements

Select a pattern: the plan view shows every hole — ● within tolerance, ◆ out of tolerance or redrill, ○ not
measured, blue dot = water present. Click a hole for its design, history and **Record measurement**:

| Field | Notes |
|---|---|
| Measured depth (m) | Required |
| Toe deviation (m) | From the deviation probe, if measured |
| Collar offset (m) | |
| Condition | Open · Partially blocked · Collapsed |
| Water present | |
| Technician, probe/instrument, time, notes | |

The result is shown immediately with its reasons.

### Classification rules

| Result | Rule (tolerances from `DEPTH_TOL` and `DEVIATION_TOL`) |
|---|---|
| **Within tolerance** | Depth difference within [min, max] and toe deviation ≤ max. |
| **Out of tolerance** | Depth difference outside the range, or toe deviation above the maximum. |
| **Redrill required** | Hole recorded as collapsed, or shortfall beyond **twice** the minimum tolerance — a redrill request to the driller. |

Depth difference = measured − planned depth. A new measurement of the same hole replaces the classification
(the history is kept).

## Holes out of tolerance

A blast cannot move to *Under inspection* while a hole is *Out of tolerance* or *Redrill required*. Either:

* re-measure after correction (redrill, cleaning), or
* **Record engineering acceptance** — reviewer name, role and justification (permission `drillhole.accept`,
  engineers and administrators). The hole becomes *Accepted by engineer*; it still counts in the deviation rate.

**Corrective action** opens a CAPA linked to the pattern.

## Other views

Depth chart with the tolerance band, bench deviation history, the approved loading reference, **CSV** of the
hole register, and a link to the pattern's face survey (3D Scanning).

## Rules

* Measurements and acceptances are locked once the blast of the pattern is fired.
* Holes still unmeasured for a blast planned in the next 7 days raise an alert, and 2 of the last 3 patterns of a
  bench with more than 10 % of holes out of tolerance raise *Repeated drillhole deviations*.

## Permissions

| Action | Permission |
|---|---|
| Patterns, design import, drilling completed, loading reference | `pattern.manage` |
| Record measurement | `drillhole.measure` |
| Engineering acceptance | `drillhole.accept` |
| Corrective action | `capa.create` |

See [Roles and permissions](../reference/permissions.md). Drillhole verification report: [Reports](12-reports.md).
