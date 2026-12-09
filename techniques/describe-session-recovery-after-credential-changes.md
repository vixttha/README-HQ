<!-- catalog
{
  "title": "Describe session recovery after credential changes",
  "summary": "State the actual policy for existing sessions after a credential change and the documented reauthentication route.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "session-security",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product supports password or credential updates."
}
-->

# Describe session recovery after credential changes

**Use when.** A product supports password or credential updates.

**Problem.** Changing credentials may leave existing sessions active or terminate them unexpectedly; users need the actual reauthentication behavior.

**Practice.** State the actual policy for existing sessions after a credential change and the documented reauthentication route.

**Example (illustrative).** A test credential change may revoke existing sessions according to the product policy.

**Limits.** Do not change real credentials or reuse actual account sessions. Distinguish password change, reset and compromised-account recovery; do not generalize their policies. The example is illustrative, not an executed result.

**Result to check.** Using two synthetic sessions in an isolated application, perform the supported credential change or recovery flow. Check which sessions remain usable, whether reauthentication is required, and whether recovery links have been invalidated where applicable.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Forgot_Password_Cheat_Sheet.md#user-resets-password). Credential resets and session invalidation are related but separate controls; the documented recovery route must match the product. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Privilege changes and session renewal](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L273-L277). The guide recommends renewing identifiers after authentication or privilege changes; the actual password-change revocation policy and affected sessions must be checked separately. This establishes source context only; the target check has not been executed.
