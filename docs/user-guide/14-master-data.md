# 14 · Master Data

The reference records every module uses: where, who, with what.

![Master Data](../media/modules/masterdata.jpg)

## Groups

| Group | Records | Who can edit |
|---|---|---|
| **Site** | Site, areas, benches | Engineers, administrators (`masterdata.manage`) |
| **People** | Personnel, training | Engineers, QSSE, administrators (`personnel.manage`) |
| **Equipment & instruments** | Equipment, instruments, monitoring stations | `masterdata.manage` |
| | Calibrations | Also technicians (`calibration.record`) |
| **Products** | Product batches | Roles that record laboratory tests |

## Working with records

* **New** opens a form built from the record definition: required fields marked `*`, choices and references as
  lists.
* Codes are stored in capitals and must be unique.
* A record that other records refer to **cannot be deleted** — the message lists where it is used. Areas,
  benches, equipment, instruments, stations and personnel can be **deactivated** instead: they disappear from
  selection lists and stay in history. *Show inactive* lists them again.
* Calibration and training certificates can be attached (📎) when editing.
* Every change is audited.

## Points that matter for the other modules

* **Instruments and calibrations** — a laboratory test made with an instrument whose calibration is not valid on
  the test date is not evaluated. Keep certificates and validity dates up to date.
* **Monitoring stations** — assign each station its seismograph, or vibration imports for it are refused. Mark
  stations that protect a structure or neighbour as *Receptor*: they define the *Vibration monitoring
  compliance* KPI.
* **Personnel** — everyone who appears in records (supervisors, blasters, technicians, responsible persons) must
  be in the roster; link user accounts to their personnel record in Users & Access.
* **Equipment status** — equipment whose status is not *Available* (*Down*, *Maintenance*) raises an alert.
  The *Equipment availability* KPI uses equipment downtime records; in this version they cannot yet be entered
  from the interface (see the [roadmap](../ROADMAP.md)).

Reference limits are added in [Settings](13-settings.md), KPI targets in [KPI Intelligence](11-kpi-intelligence.md).
