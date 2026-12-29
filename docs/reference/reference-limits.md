# Reference limits and tolerances

Blasting Intelligence compares measurements with **reference limits**: specification values, tolerances and
monitoring reference values. **The software never contains or assumes a limit.** Every value is entered by the
site from an authorized document (product specification, approved design, permit or regulatory requirement),
with that document as its source. Until a limit exists, the comparison is not made and the screen says so.

## Parameters

| Parameter | Unit | Scope | Used for | Without the limit |
|---|---|---|---|---|
| `VISCOSITY` | mPa·s | product code, or `*` | Product Laboratory: pass / fail of viscosity tests | Test recorded, result *Not evaluated* |
| `DENSITY` | g/cm³ | product code, or `*` | Density tests | Same |
| `VOD` | m/s | product code, or `*` | Velocity-of-detonation tests | Same |
| `FLOWABILITY` | s | product code, or `*` | Flowability tests | Same |
| `NOX` | ppm | product code, or `*` | NOx tests | Same |
| `PPV` | mm/s | monitoring-station code, or `*` | Vibration compliance of each event, % of reference on station cards, vibration alerts | Compliance *Not evaluated* |
| `DEPTH_TOL` | m | `*` | Drillhole verification: allowed depth difference (min and max, e.g. −0.3 / +0.5) | **Measurements refused** until set |
| `DEVIATION_TOL` | m | `*` | Drillhole verification: maximum toe deviation | **Measurements refused** until set |
| `FACE_TOL` | m | `*` | 3D scanning: tolerance band of the deviation colour scale and of the *within tolerance* statistic | Comparison shown; **saving it is refused** |
| `FRONT_DIST_MIN` | m | `*` | 3D scanning: front-row holes closer to the face than this are flagged | No flag |
| `TOE_DIST_MAX` | m | `*` | 3D scanning: front-row holes whose toe distance exceeds this are flagged | No flag |

A limit can have a minimum, a maximum or both. A limit with a specific scope (a product code or a station
code) takes precedence over the general limit (`*`) of the same parameter.

## Entering or changing a limit

**Settings → Reference limits** (permission `config.limits`: engineers and administrators).

* **New limit** — parameter, scope, minimum and/or maximum, **source document** (for example the product
  data sheet number and revision, or the permit reference), **owner** and **effective date**.
* **✎ Edit** — replace the values when the source document changes.

The software checks that at least one of minimum / maximum is given, that the minimum is lower than the
maximum, that only one limit exists per parameter and scope, and that the source document is a real reference
(the word *placeholder* is refused). Every creation and change is written to the audit trail with the old and
new values.

> [!IMPORTANT]
> In the **demonstration** the limits are *DEMO PLACEHOLDER* values for the fictional site and are labelled
> as such everywhere they are used. A production database starts with no limits at all.

## What the flags mean

A flag says that a measured value is outside a configured reference. It does not say what to do: drillhole
deviations go to the engineering acceptance or redrill process, laboratory failures open a non-conformance for
disposition, vibration exceedances and front-row flags are referred to the responsible engineer. The software
does not recommend loading, design or firing changes.

See also: [Product Laboratory](../user-guide/06-product-laboratory.md),
[Vibration Monitoring](../user-guide/07-vibration-monitoring.md),
[Drillhole Verification](../user-guide/04-drillhole-verification.md),
[3D Scanning](../user-guide/03-3d-scanning.md).
