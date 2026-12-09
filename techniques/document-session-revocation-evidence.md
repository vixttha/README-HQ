<!-- catalog
{
  "title": "Document session revocation evidence",
  "summary": "Explain what observable result confirms revocation rather than relying solely on a control label.",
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
  "use_when": "A user or administrator can revoke a session."
}
-->

# Document session revocation evidence

**Use when.** A user or administrator can revoke a session.

**Problem.** A logout response alone may not prove that the old session credential is no longer accepted.

**Practice.** Explain what observable result confirms revocation rather than relying solely on a control label.

**Example (illustrative).** A revoked disposable session can no longer access the designated protected route.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Revoke the test session and check the expected denied result.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
