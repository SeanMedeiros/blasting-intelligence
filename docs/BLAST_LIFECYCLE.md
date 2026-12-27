# Blast lifecycle

A blast is followed from planning to closure through **eight statuses**. Each step is recorded by a person; the
software checks that the records required for the next step exist and lists what is missing. It does not decide
that a blast may be fired: the *Authorized* status records an authorization issued **outside** the software,
under the site's procedures.

## The end-to-end process

```mermaid
flowchart LR
    WO["Work order<br/>Production Planning"] --> PAT["Drill pattern + design CSV<br/>Drillhole Verification"]
    PAT --> DRL["Drilling completed"]
    DRL --> SCAN["3D face profile<br/>3D Scanning"]
    DRL --> MEAS["Hole measurements<br/>Drillhole Verification"]
    SCAN --> BL["Blast workflow<br/>Blasting Operations"]
    MEAS --> BL
    BL --> AUTH{{"External authorization<br/>(site procedure)"}}
    AUTH --> FIRE["Fired"]
    FIRE --> VIB["Vibration records<br/>Vibration Monitoring"]
    FIRE --> POST["Post-blast survey"]
    FIRE --> DET["Detonator reconciliation<br/>Detonator Traceability"]
    VIB --> PBR["Post-blast review<br/>Post-Blast Analysis"]
    POST --> PBR
    PBR --> CLOSE["Blast closed"]
    DET --> CLOSE
    CLOSE --> KPI["KPIs and reports"]
```

## Statuses and what each step requires

```mermaid
stateDiagram-v2
    direction LR
    state "In preparation" as InPreparation
    state "Under inspection" as UnderInspection
    state "In progress" as InProgress
    state "Awaiting verification" as AwaitingVerification
    [*] --> Planned
    Planned --> InPreparation: pattern drilled
    InPreparation --> UnderInspection: holes verified, preparation checkpoints done
    UnderInspection --> Authorized: loading checkpoints, pre-blast checklist, external authorization recorded
    Authorized --> InProgress: firing recorded
    InProgress --> AwaitingVerification
    AwaitingVerification --> Completed: post-blast checkpoints, inventory reconciled
    Completed --> Closed: post-blast review completed, detonator documentation verified
    Closed --> [*]
```

The conditions are checked by `requirements()` in `backend/app/routers/blasting.py`. Statuses can only move
forward one step at a time.

| Moving to | Conditions checked by the software | Recorded at this step |
|---|---|---|
| **In preparation** | The drill pattern is recorded as drilled. | — |
| **Under inspection** | All required *Preparation* checkpoints are done · every hole has a measurement · no hole is *Out of tolerance* or *Redrill required* without resolution (new measurement) or engineering acceptance. | — |
| **Authorized** | All required *Loading* and *Pre-blast* checkpoints are done (except the external-authorization checkpoint, completed by this step) · the pre-blast verification checklist is completed and every item is *Yes* or *N/A*. | **Authorization reference, issued by, role** — required. The external-authorization checkpoint is completed automatically with that reference. |
| **In progress** | — | The **firing time** (now). The post-blast review is created, due `BI_POST_BLAST_REVIEW_DAYS` days later (5 by default). |
| **Awaiting verification** | — | — |
| **Completed** | All required *Post-blast* checkpoints are done · the product inventory is reconciled (received − used − returned = 0). | — |
| **Closed** | The post-blast review is *Completed* · the detonator traceability documentation is verified · no traceability exception is open. | Permission `blast.close` (engineers, administrators). |

Each transition is written to the blast's status history and to the audit trail with the account, time and
notes. Once a blast has been fired, the drillhole records of its pattern are locked.

## Who does what

| Step | Typical role | Module |
|---|---|---|
| Work order, activity sequence | Engineer / technician | [Production Planning](user-guide/02-production-planning.md) |
| Pattern, design import, drilling completed | Engineer / technician | [Drillhole Verification](user-guide/04-drillhole-verification.md) |
| Face profile, quality review | Technician | [3D Scanning](user-guide/03-3d-scanning.md) |
| Hole measurements | Technician | [Drillhole Verification](user-guide/04-drillhole-verification.md) |
| Engineering acceptance of an out-of-tolerance hole | Engineer | [Drillhole Verification](user-guide/04-drillhole-verification.md) |
| Checkpoints, checklist, inventory, status steps | Technician / engineer | [Blasting Operations](user-guide/05-blasting-operations.md) |
| Authorization to fire | **Outside the software**, under site procedure; recorded by reference | [Blasting Operations](user-guide/05-blasting-operations.md) |
| Detonator issue, reconciliation, verification | Technician / engineer / QSSE | [Detonator Traceability](user-guide/08-detonator-traceability.md) |
| Vibration import and validation | Technician | [Vibration Monitoring](user-guide/07-vibration-monitoring.md) |
| Post-blast review, engineering review | Technician / engineer | [Post-Blast Analysis](user-guide/10-post-blast-analysis.md) |
| Closure | Engineer | [Blasting Operations](user-guide/05-blasting-operations.md) |

## Post-blast review stages

The review created at firing moves through six stages, each with its own conditions
(`backend/app/routers/postblast.py`):

| Moving to | Conditions |
|---|---|
| **Verification** | A vibration record is linked to the blast · a post-blast survey exists, or the reason it does not is documented in *operational deviations*. |
| **Analysis** | No linked vibration record is *Questionable* (validate it in Vibration Monitoring) · plan-compliance statement written. |
| **Interpretation** | Operational deviations documented ("None significant" if applicable). |
| **Improvement proposal** | Fragmentation observation and visual rating (1–5) · geological observation. |
| **Documentation** | Lessons learned written ("None" if applicable). |
| **Completed** | If an improvement proposal was written, its engineering review is recorded (permission `postblast.review`). |

The improvement proposal is optional. The engineering review records the decision of a qualified engineer
(*Accepted*, *Accepted with changes*, *Not accepted*); the software does not approve changes to methods or
parameters.

## What the software never does

* It does not calculate explosive quantities, loading, stemming, timing or firing sequences, and it does not
  program or connect detonators.
* It does not authorize a blast or declare an area clear.
* It does not invent tolerances or limits; see [Reference limits](reference/reference-limits.md).
