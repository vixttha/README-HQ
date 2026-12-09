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

**Result to check.** Sign in through two isolated test contexts and inspect outcomes.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
