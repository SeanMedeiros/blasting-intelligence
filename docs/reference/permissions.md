# Roles and permissions

Every person signs in with a personal account. Each account has **one role**; the role grants a fixed set of
permissions. Every signed-in user can read the operational screens and produce every report (the account
administration and the server/backup panel are reserved to administrators); the permissions below control
what each role may **record or change**. Buttons for actions a role cannot perform are shown
disabled, with a lock icon.

| Role | Typical holder |
|---|---|
| **Administrator** | Holds every permission; manages accounts, backups and the server. |
| **Engineer** | Blasting or mining engineer: approves engineering decisions recorded in the system. |
| **Technician** | Mining technician: field records — surveys, hole measurements, tests, blast workflow. |
| **QSSE** | Quality, safety, security and environment: observations, CAPA, dispositions, training. |
| **Viewer** | Client, auditor or manager: read-only access and reports. |

## Permission matrix

The matrix is generated from `backend/app/services/security.py` (`PERMISSIONS`, `ROLE_PERMISSIONS`). The same
matrix is shown in the application under **Users & Access → Role permissions**.

<!-- generated:permissions -->
| Permission | What it allows | Admin | Engineer | Technician | QSSE | Viewer |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `survey.write` | Run survey comparisons, import point clouds, record survey quality review | ✓ | ✓ | ✓ | — | — |
| `drillhole.measure` | Record drillhole measurements | ✓ | ✓ | ✓ | — | — |
| `drillhole.accept` | Record an engineering acceptance of an out-of-tolerance hole | ✓ | ✓ | — | — | — |
| `capa.create` | Open corrective actions | ✓ | ✓ | ✓ | ✓ | — |
| `vibration.write` | Import vibration events and review data quality | ✓ | ✓ | ✓ | — | — |
| `lab.test` | Record laboratory tests | ✓ | ✓ | ✓ | — | — |
| `lab.disposition` | Disposition laboratory non-conformances | ✓ | ✓ | — | ✓ | — |
| `blast.operate` | Complete checkpoints, record inventory, inspections and status transitions | ✓ | ✓ | ✓ | — | — |
| `blast.close` | Close a blast (final approval of the record) | ✓ | ✓ | — | — | — |
| `detonator.record` | Update detonator traceability records | ✓ | ✓ | ✓ | — | — |
| `detonator.verify` | Verify detonator documentation and close traceability exceptions | ✓ | ✓ | — | ✓ | — |
| `safety.report` | Report safety observations | ✓ | ✓ | ✓ | ✓ | — |
| `safety.close` | Close safety observations and corrective actions | ✓ | ✓ | — | ✓ | — |
| `safety.configure` | Configure the risk matrix | ✓ | — | — | ✓ | — |
| `planning.write` | Reschedule and complete activities, receive deliveries | ✓ | ✓ | ✓ | — | — |
| `postblast.edit` | Edit and advance post-blast reviews | ✓ | ✓ | ✓ | — | — |
| `postblast.review` | Record the engineering review of a post-blast analysis | ✓ | ✓ | — | — | — |
| `config.targets` | Change KPI targets | ✓ | ✓ | — | — | — |
| `config.limits` | Change reference limits | ✓ | ✓ | — | — | — |
| `users.manage` | Manage user accounts | ✓ | — | — | — | — |
| `system.backup` | Create and list database backups | ✓ | — | — | — | — |
| `masterdata.manage` | Edit site, areas, benches, equipment, instruments and monitoring stations | ✓ | ✓ | — | — | — |
| `personnel.manage` | Edit personnel and training records | ✓ | ✓ | — | ✓ | — |
| `calibration.record` | Record instrument calibrations | ✓ | ✓ | ✓ | — | — |
| `pattern.manage` | Create drill patterns, import the drillhole design, record drilling completion | ✓ | ✓ | ✓ | — | — |
<!-- /generated:permissions -->

## Rules that apply to every role

* Every change is written to the **audit trail** with the account that made it, the time and the values
  (see [Concepts → Audit trail](../CONCEPTS.md#audit-trail)).
* Administrators cannot change their own role or deactivate themselves, and at least one active administrator
  must always remain.
* Deactivating an account signs it out of every open session immediately.
* Some engineering records are reserved to the Engineer and Administrator roles on purpose: the engineering
  acceptance of an out-of-tolerance hole (`drillhole.accept`), the engineering review of a post-blast
  improvement proposal (`postblast.review`), blast closure (`blast.close`), reference limits and KPI targets.
* No role can make the software authorize a blast or declare an area safe. The *Authorized* status records an
  authorization issued outside the software (reference, issuer, role) — see
  [Blast lifecycle](../BLAST_LIFECYCLE.md).

The role catalogue is fixed in code in this version; per-site custom roles are on the [roadmap](../ROADMAP.md).
