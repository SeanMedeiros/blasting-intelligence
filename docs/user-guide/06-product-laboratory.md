# 06 · Product Laboratory — QA/QC

Records the technical tests of explosive products — **viscosity, density, velocity of detonation (VOD),
flowability and NOx** — with batch traceability and instrument calibration control, and compares each result
with the specification configured by the site.

![Product Laboratory](../media/modules/laboratory.jpg)

## Overview tab

Tests and failures of the period, tests made with an expired calibration, open non-conformances, batches on
hold, results by test type, and the **instrument calibration register** (certificate, valid until).

## Test tabs

**Viscosity / Density / VOD / Flowability / NOx** — product selector, history chart against the configured
specification, list of records (click a batch for its traceability), and **Record test**:

| Field | Notes |
|---|---|
| Product batch, or blast | A batch, or a blast for field tests (VOD, NOx) |
| Instrument | Must be of the type the test requires |
| Value | Unit fixed by the test (mPa·s, g/cm³, m/s, s, ppm) |
| Date and time, technician | Not in the future |
| Test conditions, sample temperature, approved test reference, data quality, notes | |

## How a result is evaluated

```mermaid
flowchart TD
    A[Test recorded] --> B{Instrument calibration valid on the test date?}
    B -- no --> Q[Data quality set to Questionable<br/>Result: Not evaluated]
    B -- yes --> C{Data quality Valid?}
    C -- no --> N[Result: Not evaluated]
    C -- yes --> D{Reference limit for this product and test?}
    D -- no --> N2[Result: Not evaluated]
    D -- yes --> E{Value within min / max?}
    E -- yes --> P[Pass]
    E -- no --> F[Fail → non-conformance opened]
```

The limit used is the one for the batch's product code, or the general limit (`*`) of the test. The result
and the reasons are shown when the test is saved.

## Non-conformances

A failed test opens a **non-conformance** automatically. Click an open one to record the **disposition** —
*Retest*, *Quarantine*, *Reject* or *Use as is (engineering)* — with who decided and a closing note; 📎 to attach
the evidence. Two failures of the
same test on the same product within 60 days raise a *Recurring non-conformance* alert.

## Rules

* A test made with an instrument whose calibration had expired is never evaluated; the *Calibration expired*
  alert lists such tests.
* The site **sampling plan** (Settings → Record templates) says which tests each batch and each blast require;
  it drives the *Laboratory testing completion* KPI.
* No acceptance limit, formulation or safety threshold is built in: specifications come from the product data
  sheets entered as [reference limits](../reference/reference-limits.md).

## Permissions

| Action | Permission |
|---|---|
| Record a test | `lab.test` (technicians, engineers, administrators) |
| Disposition and close a non-conformance | `lab.disposition` (engineers, QSSE, administrators) |
| Record a calibration (Master Data) | `calibration.record` |

Product laboratory and QA/QC reports: [Reports](12-reports.md).
