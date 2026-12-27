# 07 · Vibration & Blast Monitoring

Peak particle velocity (PPV), frequency and air overpressure by monitoring station, with data-quality review,
event comparison and import from the seismograph software. Compliance is evaluated against the reference value
configured for each station.

![Vibration Monitoring](../media/modules/vibration.jpg)

## Station cards

One card per station: maximum PPV over 30 days, percentage of the station's reference value, and a flag when the
trend is rising. Click a card for the station's **PPV history** (with the reference line) and
**PPV vs dominant frequency**.

![Station detail](../media/modules/vibration-station.jpg)

## Events

Table of events with filters (station, data quality, compliance). Click an event for its components
(transverse, vertical, longitudinal), dominant frequency, air overpressure, distance and waveform.

* **Validate data** — set the data quality (*Valid*, *Questionable*, *No trigger*, *Invalid*) with a note. Only
  *Valid* events are evaluated for compliance and count for the *Vibration monitoring compliance* KPI.
* **Compare** — tick up to three events for a side-by-side table.

> [!NOTE]
> Waveforms are reconstructed from the stored peak values for display. Full waveform import is on the
> [roadmap](../ROADMAP.md).

## Compliance

| Compliance | Rule |
|---|---|
| **Compliant** | Valid event, PPV ≤ the station's `PPV` reference limit |
| **Exceedance** | Valid event, PPV above the reference limit — raises a critical alert |
| **Not evaluated** | Data quality not *Valid*, or no reference limit configured for the station |

The reference value comes from the site's permit or authorized document — see
[Reference limits](../reference/reference-limits.md). None is built in.

## Import CSV

**Import CSV** → download the sample if needed → **Validate only** (errors listed by row) → **Import**. Each
station must exist in Master Data with its seismograph assigned. Imported events are *Valid*.
→ [Format and checks](../reference/import-formats.md#vibration-events-csv)

**Monitoring report (CSV)** exports the events shown.

## Permissions

Importing and validating data quality need `vibration.write` (technicians, engineers, administrators).
Vibration monitoring report (PDF/CSV): [Reports](12-reports.md).
