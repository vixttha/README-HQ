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

**Problem.** A user or administrator can revoke a session. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain what observable result confirms revocation rather than relying solely on a control label.

**Example (illustrative).** A revoked disposable session can no longer access the designated protected route.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Revoke the test session and check the expected denied result.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
