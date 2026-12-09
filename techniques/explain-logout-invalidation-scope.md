<!-- catalog
{
  "title": "Explain logout invalidation scope",
  "summary": "Describe which session or tokens are invalidated and which other sessions remain active.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "session-security",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A user can sign out of one or multiple sessions."
}
-->

# Explain logout invalidation scope

**Use when.** A user can sign out of one or multiple sessions.

**Problem.** Clearing a browser cookie can leave a server-side session usable if the actual logout route does not invalidate it.

**Practice.** Describe which session or tokens are invalidated and which other sessions remain active.

**Example (illustrative).** Signing out a test browser terminates that session but does not promise termination of every device.

**Limits.** Do not infer all-device logout from one browser redirect. Identify whether associated refresh tokens or rotated session identifiers are covered. The example is illustrative, not an executed result.

**Result to check.** Using two synthetic sessions, sign out one with the supported route. Verify the logged-out fixture no longer reaches a protected resource and independently test the other session against the stated scope.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#logout-button). A client-side logout action should correspond to server-side session invalidation; scope can differ from an all-session action. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Client and server invalidation](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L313-L317). Logout should not be represented solely by cookie deletion or a redirect; other devices and refresh tokens have implementation-specific scope. This establishes source context only; the target check has not been executed.
