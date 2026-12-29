# Import and export formats

Files coming from other systems are checked line by line before anything is stored. The drillhole design and
vibration imports have a **Validate only** step that lists every error with its line number; nothing is written
until **Import** is clicked on a file without errors (vibration: valid rows are imported, rejected rows are
listed).

## Drillhole design (CSV)

*Drillhole Verification → select a pattern → Import drillhole design.* One line per hole, exported from the
drill & blast design software. A template can be downloaded from the import dialog.

| Column | Required | Range | Meaning |
|---|---|---|---|
| `hole_code` | yes | 1–20 characters, unique | Hole identifier, stored in capitals. `R<row>-<n>` (e.g. `R2-07`) also gives the row and column. |
| `x`, `y` | yes | ±10 000 000 m | Collar position in the mine grid |
| `z` | yes | ±10 000 m | Collar elevation |
| `depth_m` | yes | 0.5–150 m | Planned depth |
| `dip_deg` | no (90) | 0–90° | 90 = vertical |
| `azimuth_deg` | no (0) | 0–360° | |
| `row` | if not in the code | 1–99 | 1 = front row, nearest the free face |
| `col` | no | 1–999 | Position in the row; numbered in file order if absent |

* Separator: comma or semicolon (detected). Lines starting with `#` are ignored. Column names are not case-sensitive.
* The design can be replaced until the first hole measurement is recorded; after that it is locked.

```csv
# Drillhole design export: one line per hole, coordinates in the mine grid (m).
hole_code,x,y,z,depth_m,dip_deg,azimuth_deg,row
R1-01,1000.00,500.00,310.00,13.0,90,0,1
R1-02,1004.00,500.00,310.00,13.0,90,0,1
R2-01,1002.00,503.50,310.00,13.0,90,0,2
```

## Vibration events (CSV)

*Vibration Monitoring → Import CSV.* One line per event and station, as exported by the seismograph software.
A sample can be downloaded from the dialog.

| Column | Required | Plausible range | Rule |
|---|---|---|---|
| `station_code` | yes | — | Must exist in Master Data → Monitoring stations, with a seismograph assigned |
| `recorded_at` | yes | not in the future | ISO date-time, e.g. `2026-12-04T12:01:00` |
| `ppv_mm_s` | yes | 0–300 mm/s | Peak particle velocity; must equal the largest component when the three components are given |
| `ppv_transverse`, `ppv_vertical`, `ppv_longitudinal` | no | 0–300 mm/s | Components |
| `dominant_frequency_hz` | yes | 0.5–300 Hz | |
| `air_overpressure_db` | no | 60–180 dB | |
| `distance_m` | no | 1–50 000 m | Distance from the blast |
| `blast_code` | no | — | Links the event to a blast (must exist) |

An event that already exists for the same station and minute is refused as a duplicate. Imported events are
*Valid*; their compliance is evaluated against the station's `PPV` reference limit.

```csv
station_code,recorded_at,ppv_mm_s,ppv_transverse,ppv_vertical,ppv_longitudinal,dominant_frequency_hz,air_overpressure_db,distance_m,blast_code
V-01,2026-12-04T12:01:00,2.35,2.35,1.80,1.42,18.5,112.0,1450,BL-26-0436
```

## Point clouds (3D surveys)

*3D Scanning → Import survey* — area, optional bench, survey type (*Face profile*, *Post-blast* or *Muckpile*),
survey date and the file.

| Format | Extensions | Content read |
|---|---|---|
| Text | `.xyz`, `.csv`, `.txt` | `x y z [intensity]` per line; separators comma, semicolon, space or tab; header and `#` lines skipped |
| PLY | `.ply` | Vertex `x`, `y`, `z` and optional `intensity`; ASCII or binary (little / big endian) |
| LAS | `.las` | Coordinates and intensity |
| LAZ | `.laz` | Same as LAS; requires the optional package `lazrs` on a site server (`pip install lazrs`) |

* Up to **200 MB** per file and at least 100 valid points. Clouds larger than 400 000 points are uniformly
  decimated for display and analysis; the original point count is kept with the survey.
* **No registration is applied**: the cloud must already be in the same coordinate system as the surveys and
  design it will be compared with.
* A new import starts with quality status *Pending* until it is reviewed.

**Export** (selected survey): PLY (binary, with deviation when a comparison is shown), LAS, XYZ, CSV (with
deviation) and OBJ (surface mesh).

## Evidence files

Photos (JPG, PNG, WebP), PDF, Word (`.docx`), Excel (`.xlsx`), CSV and text, up to 25 MB each
(`BI_ATTACHMENT_MAX_MB`). The type is recognised from the file **content**, not its name: a file whose content
does not match its extension is refused, as are Office files with macros, executables, HTML and SVG. See
[Concepts → Evidence files](../CONCEPTS.md#evidence-files).

## Reports and data exports

PDF and CSV reports: see [Reports](reports.md). Every table of the operational database can be exported as CSV
from *Reports → Operational database* (current page).
