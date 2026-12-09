<!-- catalog
{
  "title": "Document simultaneous session policy",
  "summary": "State the actual supported behavior when a new session is established and provide the applicable management route.",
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
  "use_when": "A service permits or restricts concurrent signed-in sessions."
}
-->

# Document simultaneous session policy

**Use when.** A service permits or restricts concurrent signed-in sessions.

**Problem.** Users may assume signing in on one device invalidates another device when the product actually permits concurrent sessions.

**Practice.** State the actual supported behavior when a new session is established and provide the applicable management route.

**Example (illustrative).** A second disposable browser session either coexists or replaces the first as documented.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Open two synthetic sessions, authenticate the second and check whether the first remains authorized according to the documented policy.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Simultaneous logons](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L441-L443). The permitted concurrent session behavior is an application decision, not a universal rule. This establishes source context only; the target check has not been executed.
