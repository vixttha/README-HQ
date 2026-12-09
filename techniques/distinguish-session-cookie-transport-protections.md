<!-- catalog
{
  "title": "Distinguish session cookie transport protections",
  "summary": "Describe configured cookie attributes and their applicable deployment context without promising protections absent from the actual environment.",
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
  "use_when": "A service relies on cookie-based authentication."
}
-->

# Distinguish session cookie transport protections

**Use when.** A service relies on cookie-based authentication.

**Problem.** Cookie attributes can protect one transport or script-access boundary without providing every expected session protection.

**Practice.** Describe configured cookie attributes and their applicable deployment context without promising protections absent from the actual environment.

**Example (illustrative).** A production HTTPS deployment has separately documented cookie settings from local HTTP development.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** With a synthetic session, inspect cookie attributes in a supported browser and compare them with the documented deployment policy; do not publish cookie values.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Cookie attributes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L131-L166). Secure, HttpOnly and SameSite serve different purposes; none proves complete session security. This establishes source context only; the target check has not been executed.
