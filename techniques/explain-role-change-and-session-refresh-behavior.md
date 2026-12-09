<!-- catalog
{
  "title": "Explain role change and session refresh behavior",
  "summary": "Describe when updated permissions take effect and whether the current session needs renewal.",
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
  "use_when": "A user's privileges may change during an existing session."
}
-->

# Explain role change and session refresh behavior

**Use when.** A user's privileges may change during an existing session.

**Problem.** A permission change may not be reflected immediately by an already issued session or token.

**Practice.** Describe when updated permissions take effect and whether the current session needs renewal.

**Example (illustrative).** A test role change is recognized according to the documented refresh policy.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Change a synthetic role in an isolated account; attempt the protected operation with the existing and renewed sessions and compare their results.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Renewal after privilege changes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L273-L277). Identifier renewal and effective resource authorization are separate; neither establishes when a particular target refreshes permission data. This establishes source context only; the target check has not been executed.
