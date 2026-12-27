# 05 · Blasting Operations

Follows each blast through eight statuses, from planning to closure, with its checkpoints, pre-blast
verification checklist and product inventory. The software checks that the required records exist before each
step; it does not authorize blasting.

![Blasting Operations](../media/modules/blasting.jpg)

## Creating a blast

**New blast** — the blast work order, a pattern of the same area **with its design imported** (one blast per
pattern), approved plan reference, planned date, supervisor, blaster and equipment. The blast starts *Planned*
with the site's checkpoints and pre-blast checklist (Settings → Record templates). A planned blast with nothing
recorded can be deleted.

## The status board

Blasts are shown in columns by status: *Planned → In preparation → Under inspection → Authorized → In progress →
Awaiting verification → Completed → Closed*. A blast whose next step is blocked is marked.

![Blast detail](../media/modules/blasting-detail.jpg)

Select a blast to see the workflow bar and the **Next step** box with every unmet condition. When the list is
empty, **Record next status**. The conditions of each step are listed in
[Blast lifecycle](../BLAST_LIFECYCLE.md#statuses-and-what-each-step-requires).

### Recording the authorization

Moving to **Authorized** asks for the **authorization reference**, **issued by** and **role** of the person who
authorized the blast under the site's procedure. The software records them — it does not authorize. The
external-authorization checkpoint is completed automatically with that reference.

Moving to **In progress** records the firing time and creates the post-blast review.

## Tabs

| Tab | Use |
|---|---|
| **Checkpoints** | Grouped by stage (*Preparation, Loading, Pre-blast, Post-blast*). Mark each done with an evidence reference; 📎 to attach a file. Required checkpoints gate the next status. |
| **Pre-blast checklist** | Answer each item **Yes / No / N/A**; *No* needs a comment. **Complete checklist** when done. Every item must be *Yes* or *N/A* to move to *Authorized*. |
| **Inventory** | Product movements: *Received*, *Used*, *Returned*, with quantity (t, kg or units) and product. The balance must be 0 to move to *Completed*. Administrative reconciliation only. |
| **Linked records** | Pattern and holes, surveys, vibration events, laboratory tests, post-blast review, delays. |
| **Evidence files** | Files attached to the blast. |
| **Status history** | Every transition with account, time and notes. |

## Rules

* Statuses move forward one step at a time; each transition is audited.
* Blasts at *Authorized* or later without an authorization reference appear in the *Records incomplete* alert.
* Closing needs the post-blast review completed and the detonator documentation verified with no open exception.

## Permissions

| Action | Permission |
|---|---|
| New blast, delete a planned blast | `planning.write` |
| Checkpoints, checklist, inventory, status steps | `blast.operate` |
| Close the blast | `blast.close` (engineers, administrators) |

Blasting activity report (PDF/CSV): **PDF** on the blast, or [Reports](12-reports.md).
