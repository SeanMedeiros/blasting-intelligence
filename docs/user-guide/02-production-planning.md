# 02 · Production Planning

Plans production and delivery activities against the engineering forecast and records what actually happened:
dates, changes and their causes, delays, tonnes and deliveries.

![Production Planning](../media/modules/planning.jpg)

## Work orders

**New work order** — title, area, type (*Blast*, *Survey campaign*, *Laboratory sampling*), planned dates,
engineering forecast reference and forecast tonnes. The code is numbered automatically (`WO-YY-NNNN`) unless
entered.

Select a work order to:

* **Create the standard activity sequence** around the blast date, from the site template (Settings → Record
  templates). The default sequence is: drilling −5 days, 3D face survey −4 d, hole verification −3 d, loading
  and blast 0, post-blast survey +1 d, post-blast review +5 d.
* **Add** single activities.
* **Start**, **complete** (with actual tonnes) or **cancel** it. Cancelling needs a reason and is refused once
  a blast of the work order has started.

## Calendar and Gantt

Two-week calendar or Gantt view (arrows to move in time). Click an activity to:

* **Reschedule** — new date, **cause category** (weather, equipment, product supply, client access, redrill,
  waiting for clearance, wildlife in exclusion zone, other), description and optional delay hours. Each change is
  kept in the *schedule change log*; delay hours feed the *Operational downtime* KPI.
* **Mark done** — the activity's actual date. (Blast execution itself is recorded in
  [Blasting Operations](05-blasting-operations.md).)

## Deliveries

**New delivery** — product, destination area, date, planned quantity and document reference. **Receive** with
the date, delivered quantity and bill of lading.

## Charts and lists

Forecast vs actual tonnes per week, delay Pareto by cause, work orders, deliveries, schedule change log.

## Rules

* Activities completed on their planned date count for *Schedule adherence*; cancelled activities are excluded
  from the schedule KPIs.
* Three delay events of the same cause in 30 days raise a *Repeated delays* alert.

## Permissions

Creating work orders, rescheduling and completing activities, and receiving deliveries need `planning.write`
(technicians, engineers, administrators). See [Roles and permissions](../reference/permissions.md).
