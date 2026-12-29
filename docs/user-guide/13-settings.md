# 13 · Settings

Reference limits, record templates, KPI targets (read-only here), the server's access details, and the database
and backups.

![Settings](../media/modules/settings.jpg)

## Reference limits

Every specification, tolerance and monitoring reference used by the application: parameter, scope, minimum,
maximum, unit, source document, owner, effective date. **New limit** adds one, **✎** replaces its values.
Placeholders in the demonstration are labelled *DEMO PLACEHOLDER*.
→ [Reference limits](../reference/reference-limits.md) (parameters, rules, where each is used)

## Record templates

Engineers and administrators (`masterdata.manage`) define the site's own procedure. A **source document** is required; changes apply
to records created afterwards.

| Template | Format (one per line) | Used by |
|---|---|---|
| Blast checkpoints | `STAGE \| text` — stages `PREPARATION`, `LOADING`, `PRE_BLAST`, `POST_BLAST` | New blasts. The external-authorization checkpoint cannot be removed (recognised in English or French). |
| Pre-blast checklist | Item text | New blasts |
| Standard activity sequence | `ACTIVITY \| days` relative to the blast date | Production Planning → *Create the standard activity sequence* |
| Laboratory sampling plan | `BATCH \| TEST` or `BLAST \| TEST` | *Laboratory testing completion* KPI |

## KPI targets

Read-only list; targets are set in [KPI Intelligence](11-kpi-intelligence.md).

## Server access (administrators)

How users reach the server: address, HTTPS on or off, certificate validity and names, accepted server names. An
orange or red certificate badge — and a dashboard alert 30 days before expiry — means the certificate must be
renewed ([DEPLOYMENT.md](../DEPLOYMENT.md)).

## Database & backups (administrators)

Database type, schema version, the automatic backup schedule, the latest backups and **Back up now**. Restoring
is done with the server stopped ([INSTALLATION.md → Backups and restore](../INSTALLATION.md#backups-and-restore)).

## Permissions

| Action | Permission |
|---|---|
| Reference limits | `config.limits` |
| Record templates | `masterdata.manage` (engineers, administrators) |
| Server status, backups | `system.backup` (administrators) |
