# 08 · Electronic Detonator Traceability

Administrative traceability of electronic detonators per blast: inventory lot, units issued, used and returned,
inspection and documentation status, exceptions and verification.

> [!IMPORTANT]
> This module is administrative only. It contains **no** programming, wiring, connection or firing information,
> and it does not interact with any blasting system.

![Detonator Traceability](../media/modules/detonators.jpg)

## Recording

1. **Record detonator issue** for a blast — inventory lot, units issued, equipment asset tag, authorized
   personnel and procedure reference.
2. **Reconcile** — record units used and units returned, and whether the inspection is done. Used + returned
   cannot exceed units issued. If issued − used − returned is not zero, a **traceability exception** is opened
   automatically (to be reported to QSSE under the site procedure).
3. **Close each exception** with its resolution.
4. **Verify documentation** (name of the verifier) — refused while units are not reconciled, the inspection is
   not done, or an exception is open. A verified record is locked, and it is required to close the blast.

Every change is kept in the record's **audit trail**.

## Rules

* Records with incomplete documentation appear in the *Records incomplete* alert.
* A blast cannot be **Closed** until its detonator documentation is verified and no exception is open.

## Permissions

| Action | Permission |
|---|---|
| Record issue, reconcile units | `detonator.record` (technicians, engineers, administrators) |
| Verify documentation, close exceptions | `detonator.verify` (engineers, QSSE, administrators) |
