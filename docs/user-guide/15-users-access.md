# 15 · Users & Access

Account administration (administrators only).

![Users & Access](../media/modules/users.jpg)

## Accounts

The list shows each account's role, status (*Active*, *Locked*, *Password change pending*, *Inactive*), last
sign-in and open sessions, next to the **role permission matrix**.

**New user** — username, full name, e-mail, role, optional link to the personnel roster, and a temporary
password: the user must choose a new one at first sign-in.

Click an account to:

* edit it or change its **role**;
* **deactivate** it — the user is signed out of every session at once;
* **unlock** it after failed sign-in attempts;
* **reset its password** (temporary, to be changed at next sign-in);
* review its **recent activity** (audit trail).

## Rules

* You cannot change your own role or deactivate yourself, and at least one active administrator must remain.
* Passwords: at least `BI_PASSWORD_MIN_LENGTH` characters (10 by default). Lock-out after 5 failed attempts for
  15 minutes. Sessions end after 2 h of inactivity or 12 h in total.
* Lost administrator password: another administrator resets it here, or on the server
  `python -m app.manage set-password admin` (also unlocks the account).

See [Roles and permissions](../reference/permissions.md) for what each role can do.
