# Getting started

## 1. Choose how to run it

| You want to… | Use | Guide |
|---|---|---|
| Try it, or use it on **one computer** | **Desktop application** (Windows, macOS, Linux) — installer, nothing else to install | [DESKTOP.md](DESKTOP.md) |
| Give **several people** access to one shared database | **Site server** on a Windows (or Linux) computer, reached over HTTPS from a browser | [INSTALLATION.md](INSTALLATION.md) then [DEPLOYMENT.md](DEPLOYMENT.md) |
| Develop or evaluate the code | Source checkout | [CONTRIBUTING.md](../CONTRIBUTING.md) |

Both run the same application with the same database format; a site can start on the desktop and move to a
server later (copy the data folder, or use `manage copy-db` for PostgreSQL).

## 2. Look around in the demonstration (10 minutes)

Open the **Demonstration** (desktop) or `start_demo.bat` (server, http://127.0.0.1:8001) and sign in as
`jgagnon` (engineer) with the password `Demo-2026!`. The fictional site *Lac-Boréal Mine* has several months
of records; its date is fixed at 4 December 2026.

1. **Dashboard** — click a KPI tile to see how it is calculated; open an alert to see its rule and records.
2. **Blasting Operations** — select blast `BL-26-0437`: the *Next step* box lists what is still missing before
   it can move on.
3. **Drillhole Verification** — select its pattern: planned vs measured holes, the one out of tolerance (diamond).
4. **3D Scanning** — rotate the face profile, colour it by deviation, move the vertical section.
5. **Vibration Monitoring** — click station `V-03` for its PPV history against the reference.
6. **KPI Intelligence** → *Monthly report PDF*.
7. Switch the language with **FR** in the top-right corner.

## 3. Start your site

On the first start of a production database:

1. **Sign in as administrator.**
   - Desktop: the start window shows the one-time password of `admin`.
   - Server: `setup.bat` asked for the administrator, or the password is in `data\initial-admin-password.txt`.

   Choose your own password when asked.
2. **Follow the *Getting started* checklist** on the dashboard. Each step opens the screen where it is done and
   shows how many records exist; the checklist disappears when every step has at least one record.

   | # | Step | Where | Notes |
   |---|---|---|---|
   | 1 | Site | Master Data → Site | Name, region, client |
   | 2 | Areas | Master Data → Areas | Pits, zones |
   | 3 | Benches | Master Data → Benches | Per area |
   | 4 | Personnel | Master Data → Personnel | Everyone who appears in records (blasters, technicians, responsible persons) |
   | 5 | Equipment | Master Data → Equipment | Drills, trucks, scanners… |
   | 6 | Instruments | Master Data → Instruments | Viscometers, scales, VOD recorders, seismographs… |
   | 7 | Calibrations | Master Data → Calibrations | Tests with an expired calibration are not evaluated |
   | 8 | Monitoring stations | Master Data → Monitoring stations | Assign each its seismograph |
   | 9 | Reference limits | Settings → New limit | From authorized documents — see [Reference limits](reference/reference-limits.md) |
   | 10 | KPI targets | KPI Intelligence → ✎ | Agreed with management or the client |
   | 11 | User accounts | Users & Access → New user | One per person, with the right [role](reference/permissions.md) |

3. **Review the record templates** (Settings → Record templates): blast checkpoints, pre-blast checklist,
   standard activity sequence and laboratory sampling plan. Replace the defaults with your site's procedure.
4. **Run your first blast** through the workflow: work order → pattern and design import → drilling completed →
   face survey and hole measurements → blast workflow → firing → vibration → post-blast review → closure.
   The sequence and its checks are described in [Blast lifecycle](BLAST_LIFECYCLE.md).
5. **Set up backups**: automatic daily backups are on by default; arrange a copy to another disk or network
   folder ([INSTALLATION.md → Backups](INSTALLATION.md#backups-and-restore)).

## 4. Learn the modules

The [User guide](user-guide/README.md) has one page per module, with what each screen shows, the tasks done
there, and the rules the software enforces.
