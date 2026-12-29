# 10 · Post-Blast Analysis

Structured review of each fired blast: the data is collected automatically, verified and analysed, the
observations and lessons learned are written, and any improvement proposal goes to a qualified engineer.

![Post-Blast Analysis](../media/modules/postblast.jpg)

## The review

A review is created automatically when a blast is recorded as fired, due `BI_POST_BLAST_REVIEW_DAYS` days later
(5 by default). Select it in the list (stage, due date, fragmentation rating, overdue flag).

![Review detail](../media/modules/postblast-detail.jpg)

**Data collected automatically** from the other modules: drillhole verification (holes, measured, out of
tolerance, average toe deviation, water), checkpoints, vibration records at each station, surveys and
comparisons, laboratory tests, delays, tonnes against forecast, product inventory, traceability exceptions.

**Analysis fields** — plan compliance, operational deviations, fragmentation observation and visual rating
(1–5), oversize, geological observation, lessons learned, improvement proposal (optional). **Save**, then
**Next stage**.

## Stages

*Data collection → Verification → Analysis → Interpretation → Improvement proposal → Documentation → Completed.*
Each step lists what is missing; the conditions are in
[Blast lifecycle → Post-blast review stages](../BLAST_LIFECYCLE.md#post-blast-review-stages).

## Engineering review

If an improvement proposal is written, the review cannot be completed until a qualified engineer records the
**engineering review**: reviewer, decision (*Accepted*, *Accepted with changes*, *Not accepted*) and comment. The software
records the decision; it does not approve changes to methods or parameters.

## Comparing blasts

Tick 2 to 4 blasts and click **Compare**: their collected data side by side.

## Rules

* A completed review is required to close the blast.
* Reviews not completed by their due date are overdue, raise an alert, and count against the *Post-blast report
  completion* KPI.

## Permissions

| Action | Permission |
|---|---|
| Edit and advance a review | `postblast.edit` (technicians, engineers, administrators) |
| Engineering review | `postblast.review` (engineers, administrators) |

**PDF** on a review opens the blasting activity report of that blast.
