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

**Result to check.** Compare authenticated state in isolated origin contexts.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
