# Concepts

The ideas behind Blasting Intelligence that apply to every module. Read this once before using the application
on a real site.

- [Scope: what the software does and does not do](#scope)
- [Production and demonstration](#production-and-demonstration)
- [The operational date](#the-operational-date)
- [Accounts, roles and sessions](#accounts-roles-and-sessions)
- [Audit trail](#audit-trail)
- [Reference limits, tolerances and targets](#reference-limits-tolerances-and-targets)
- [Master data and record templates](#master-data-and-record-templates)
- [Evidence files](#evidence-files)
- [Records that lock](#records-that-lock)
- [Languages](#languages)

## Scope

Blasting Intelligence is a **documentation, monitoring and analysis** platform for drilling and blasting
services. It keeps the field and laboratory records, checks them against configured references, follows each
blast through its workflow, and turns the records into KPIs and reports.

| It does | It does not |
|---|---|
| Record what was planned, measured, tested, inspected and decided, by whom and when | Calculate explosive quantities, loading, stemming, timing or firing sequences |
| Compare measurements with **limits entered from authorized documents** | Contain, assume or recommend any technical or regulatory limit |
| Check that the records required for each workflow step exist | Authorize a blast or declare an area clear |
| Keep **document references** (approved plan, loading parameters, authorization) | Store or interpret the content of those documents |
| Keep administrative detonator traceability (lots, units, verification) | Program, wire, connect or fire detonators |
| Draft report narratives by fixed rules for a person to check | Replace engineering judgement, site procedures, permits or qualified blasters |

Engineering and safety decisions stay with qualified people. Where the software records such a decision —
engineering acceptance of a hole, engineering review of an improvement proposal, external authorization — it
records **who** decided, in **what role**, and **why**.

## Production and demonstration

The application runs in one of two modes, which never share a folder, a database or a port.

| | Production | Demonstration |
|---|---|---|
| Purpose | The site's real records | Training, evaluation, presentations |
| Date | Real date in the site time zone | Fixed: Friday 4 December 2026 |
| Database at first start | Empty, except the first administrator | Fictional site "Lac-Boréal Mine" with several months of records |
| Limits and targets | None until the site enters them | *DEMO PLACEHOLDER* values, labelled everywhere |
| Marking | — | Orange banner and *DEMONSTRATION DATA — FICTIONAL SITE* on every report |
| Reset | Not possible | Regenerated on demand |

Site server: `start.bat` / `start_demo.bat`. Desktop application: *My site* / *Demonstration* in the start window.

## The operational date

"Today" is the date in the site's time zone (`BI_TIMEZONE`, default America/Toronto), shown in the header. Due
dates, *overdue* flags, default periods and KPI periods all follow it — not the clock of the computer used to
view the page. Records cannot be dated in the future (one day of margin is allowed for time-zone differences).

## Accounts, roles and sessions

* **One account per person.** The account's name is written into every record it creates and every change it
  makes, and printed on reports it produces.
* **Five roles** — Administrator, Engineer, Technician, QSSE, Viewer — each with a fixed set of permissions
  ([matrix](reference/permissions.md)). Actions a role cannot perform are shown disabled with a lock.
* **Passwords**: at least 10 characters (`BI_PASSWORD_MIN_LENGTH`). New accounts and reset passwords are
  temporary: the user must choose a new one at first sign-in. Passwords are stored as salted scrypt hashes.
* **Lock-out**: 5 failed sign-ins lock the account for 15 minutes; an administrator can unlock it earlier.
* **Sessions** end after 2 hours without activity or 12 hours in total, and when the account is deactivated.

## Audit trail

Every creation, change, status transition, sign-in, failed sign-in and account change is written to a permanent
audit log with the account, time, record and values. The log cannot be edited or deleted from the application.

Where to see it: the **status history** of a blast, the **audit trail** of a detonator record, the **history** of
a drillhole, the record of who changed a limit or a target (Settings, KPI Intelligence), and the **recent
activity** of each account (Users & Access, administrators).

## Reference limits, tolerances and targets

* **Reference limits** — product specifications, drillhole and face tolerances, vibration reference values.
  Entered in *Settings* from an authorized document, with that document, an owner and an effective date. Without
  a limit, the comparison is not made: a laboratory result is *Not evaluated*, a vibration event's compliance is
  *Not evaluated*, and hole measurements are refused until the drillhole tolerances exist.
  → [Reference limits](reference/reference-limits.md)
* **KPI targets** — set in *KPI Intelligence* with a source and a direction. Without a target the indicator shows
  *No target set*. → [KPI definitions](reference/kpis.md)
* **Risk matrix thresholds** — set in *Safety & QSSE* with a source document.

Every change to these values is audited with the old and new values.

## Master data and record templates

* **Master data** — site, areas, benches, personnel and training, equipment, instruments and calibrations,
  monitoring stations, product batches. Referenced by every module. A record in use cannot be deleted, but most
  can be **deactivated**: it disappears from selection lists and stays in history.
  → [Master Data](user-guide/14-master-data.md)
* **Record templates** (Settings) — the site's blast checkpoints, pre-blast checklist, standard activity sequence
  and laboratory sampling plan. Changes apply to records created afterwards; existing records keep the version
  they were created with.

## Evidence files

Photos and documents can be attached to blasts, checkpoints, checklists, observations, corrective actions,
non-conformances, patterns, detonator records, post-blast reviews, work orders, calibrations and training
records.

* Accepted: JPG, PNG, WebP, PDF, Word (`.docx`), Excel (`.xlsx`), CSV and text, up to 25 MB. The type is
  checked from the file's content; files with macros, executables, HTML and SVG are refused.
* Each file records who attached it, when, and its **SHA-256 fingerprint**, checked again at every download.
* **Files are never deleted.** The person who attached a file can void it within 24 hours, with a reason;
  an administrator can void any file. A voided file stays listed, crossed out, for the audit trail.
* Files are included in every backup.

## Records that lock

To keep the record of what happened intact, some records stop being editable:

* Drillhole design: replaceable until the first hole measurement.
* Drillhole measurements and acceptances: locked once the blast of the pattern is fired.
* Blast statuses: forward only, one step at a time; a *Planned* blast with nothing recorded can be deleted.
* Detonator documentation: verification is refused while an exception is open.
* Evidence files: voided, never deleted.

## Languages

The interface, alerts, error messages, KPI names and formulas, and PDF reports are available in **English and
French** (Québec terminology); each user chooses with the EN / FR buttons. Numbers follow the language
(1,234.5 / 1 234,5). Texts the system writes into records (for example the note recorded with an authorization)
use the **site language** (`BI_DEFAULT_LANGUAGE`) so that records read the same whoever triggered them. Data
typed by users is stored as written. CSV column names are technical codes in both languages.
