# 03 · 3D Scanning & Free-Face Profiling

Displays 3D surveys of the free face, compares them with the design face or with another survey, and measures
the distance from the face to the front-row holes. It is a measurement tool: flags are referred to the drill &
blast engineer, and the application does not recommend loading or design changes.

![3D Scanning](../media/modules/scanning.jpg)

## Viewing a survey

1. Select a survey in **Scan history** (filter by type and bench). Each survey shows its type (*Face profile*,
   *Post-blast*, *Muckpile*), date, point count and quality status.
2. Toolbar:
   * colour by **Deviation**, **Elevation** or **Intensity**;
   * display **Points**, **Mesh** or **Both**;
   * **Compare with** the design face or another survey; show the reference surface; show the planned holes;
   * point size.
3. Mouse: drag to rotate, right-drag to pan, wheel to zoom. The gizmo shows the local face axes.
4. **Vertical section** slider → the profile chart below the viewer. Clicking a row of the front-row distance
   table moves the section to that hole.

## Geometric deviation

The **Geometric deviation** card gives the statistics (mean, spread, share within tolerance) and the histogram
of the comparison. **Save to database** stores the comparison with your name; saving is refused until the face
tolerance `FACE_TOL` is configured in Settings.

## Front-row distance

For pre-blast face profiles, the table gives for each front-row hole the minimum distance from the face and the
toe distance. A hole is flagged when it is closer than `FRONT_DIST_MIN` or its toe distance exceeds
`TOE_DIST_MAX` — only if those reference limits are configured.

## Quality review

Every survey has a quality status: **Accepted**, **Under review**, **Rejected** (reason required) or
**Pending**. An imported survey starts *Pending*. The *3D survey completion* KPI counts only *Accepted* pre-blast
profiles, and *Pending* surveys appear in the *Records incomplete* alert.

## Import and export

* **Import survey** — XYZ / CSV / TXT, PLY, LAS (LAZ with the optional `lazrs` package), up to 200 MB, with
  area, bench, type and date. The cloud must already be in the site's common coordinate system: **no
  registration is applied**. Large clouds are decimated to 400 000 points for display.
* **Export** — PLY, LAS, XYZ, CSV (with deviation when compared) or OBJ (mesh).

Formats in detail: [Import and export formats](../reference/import-formats.md#point-clouds-3d-surveys).

## Permissions

Importing, saving comparisons and recording the quality review need `survey.write` (technicians, engineers,
administrators). Viewing and exporting are open to every signed-in user.

> [!NOTE]
> In the demonstration the surveys are synthetic clouds generated for the fictional site.
