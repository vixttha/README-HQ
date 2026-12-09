<!-- catalog
{
  "title": "Document authentication state boundaries between origins",
  "summary": "Explain whether authentication is shared across those origins and which supported sign-in route applies.",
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
  "use_when": "A web product uses multiple origins or domains."
}
-->

# Document authentication state boundaries between origins

**Use when.** A web product uses multiple origins or domains.

**Problem.** A login on one origin may not authenticate a different origin even if both belong to the same product.

**Practice.** Explain whether authentication is shared across those origins and which supported sign-in route applies.

**Example (illustrative).** Two test origins have separate sessions unless an explicit integration supplies shared authentication.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Use two controlled origins and a test account; inspect whether the credential is sent and whether each origin independently authorizes access.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Domain and path attributes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L166). Cookie scope is not identical to origin isolation, and a shared domain does not establish shared authorization. This establishes source context only; the target check has not been executed.
