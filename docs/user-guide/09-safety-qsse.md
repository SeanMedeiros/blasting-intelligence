# 09 · Safety & QSSE

Safety observations with risk classification, corrective and preventive actions (CAPA) with closure evidence,
inspections and training status, and the site's configurable risk matrix.

![Safety & QSSE](../media/modules/safety.jpg)

## Observations

**New observation** — type (*Observation, Hazard, Near miss, Incident, Positive*), description, date and time,
area and location, responsible person, **likelihood** and **severity** (1–5), corrective action, due date.

* Every field is required except the due date, including a corrective action (not needed for *Positive*
  observations, which are recorded closed).
* The risk level is **likelihood × severity** classified by the site's risk matrix (*Low, Medium, High,
  Critical*).
* Without a due date, the due date is today + 3 days for *High / Critical*, + 14 days otherwise.
* A *High* or *Critical* observation **opens a corrective action** automatically, owned by the responsible
  person.

**Close** an observation with its closure evidence (what was done and how it was checked; at least 10
characters); 📎 to attach photos or documents.

## Corrective & preventive actions

All CAPA with owner, source (observation, drillhole…), due date and status; overdue actions are shown in red and
raise an alert. **Close** with closure evidence. Corrective actions are opened from *High / Critical*
observations and from [Drillhole Verification](04-drillhole-verification.md) (*Corrective action*).

## Inspections

Pre-blast verification checklists (one per blast, completed in [Blasting Operations](05-blasting-operations.md))
and other recorded inspections, with their status; click one to see its checklist. Inspections past their due
date without completion raise an alert.

## Training

Training records of the personnel (recorded in Master Data → Training) with their expiry; expired and soon
expiring trainings are flagged and raise alerts (30 days ahead).

## Risk matrix

The matrix shows open observations by likelihood and severity. **Configure thresholds** sets the maximum score
of *Low*, *Medium* and *High* (strictly increasing; *Critical* above) with the **source document** — the site's
risk procedure. The default thresholds (4 / 9 / 16) are a starting point to be replaced by the site's own.

## Permissions

| Action | Permission |
|---|---|
| New observation | `safety.report` (all roles except Viewer) |
| Close observations and actions | `safety.close` (engineers, QSSE, administrators) |
| Open a corrective action from a drillhole | `capa.create` |
| Configure the risk matrix | `safety.configure` (QSSE, administrators) |
| Training records | `personnel.manage` (Master Data) |
