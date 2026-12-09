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

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Use two test sessions; log out of one, then check the protected endpoint from each according to the documented local or global logout behavior.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Client and server invalidation](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L313-L317). Logout should not be represented solely by cookie deletion or a redirect; other devices and refresh tokens have implementation-specific scope. This establishes source context only; the target check has not been executed.
