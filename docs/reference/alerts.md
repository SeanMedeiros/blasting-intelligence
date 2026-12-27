# Alerts

The dashboard lists alerts computed from the records each time it is opened. Every alert shows the **rule**
that raised it and the **records** concerned, and links to the module where they are handled. Alerts are not
stored and cannot be dismissed: an alert disappears when the records no longer meet its condition. The rules
are in `backend/app/analytics/rules.py`.

> [!NOTE]
> The thresholds marked *built-in* below (for example "more than 10 % of holes") are fixed screening rules of
> the software that draw attention to a pattern. They are not specification, design or regulatory limits; those
> always come from [reference limits](reference-limits.md).

| Alert | Severity | Condition | Module |
|---|---|---|---|
| **Calibration expired** | High | The latest calibration of an instrument has expired. The alert also lists the tests recorded with it after expiry (set to *Questionable*, not evaluated). | Product Laboratory |
| **Calibration due soon** | Low | The latest calibration expires within 30 days. | Settings / Master Data |
| **Repeated drillhole deviations** | High | On a bench, at least 2 of the last 3 measured patterns have more than 10 % of holes out of tolerance (built-in). | Drillhole Verification |
| **Recurring non-conformance** | High | At least 2 failed tests of the same type on the same product in the last 60 days. | Product Laboratory |
| **Vibration above reference value** | Critical | An event in the last 30 days exceeds the station's `PPV` reference limit. | Vibration Monitoring |
| **Rising vibration trend** | Medium | Over the last 8 events of a station (at least 3 valid), PPV rises by more than 0.15 mm/s per event and the peak reaches 60 % of the station's reference (built-in). | Vibration Monitoring |
| **Overdue inspections** | Medium | Scheduled inspections past their due date without a completion record. | Safety & QSSE |
| **Overdue corrective / preventive actions** | High | Open actions past their due date. | Safety & QSSE |
| **Post-blast reviews overdue** | Medium | Reviews not completed by their due date. | Post-Blast Analysis |
| **Records incomplete** | Low | Blasts at *Authorized* or later without an authorization reference; detonator records with incomplete documentation; 3D surveys still *Pending* quality review. | Reports |
| **Repeated delays** | Medium | At least 3 delay events of the same cause category in the last 30 days. | Production Planning |
| **Holes pending verification** | Medium | A blast planned in the next 7 days, past *Planned*, still has holes without a measurement. | Drillhole Verification |
| **Training expired / expires soon** | High / Low | A training record has expired, or expires within 30 days. | Safety & QSSE |
| **Equipment unavailable** | Medium | Equipment whose status is not *Available*. | Production Planning |
| **HTTPS certificate expires** | High (Critical under 7 days) | The site server's certificate expires within 30 days (servers with built-in HTTPS). | Settings |

"Today" and "the last N days" follow the operational date of the site (see [KPI definitions](kpis.md#period-and-today)).
