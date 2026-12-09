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

**Limits.** Do not exercise revocation on another person's account. Distributed stores and separate tokens may have different revocation boundaries. The example is illustrative, not an executed result.

**Result to check.** Create a disposable test session, confirm access to a harmless protected fixture, invoke the supported revocation action, and repeat the authorized request from that same fixture session. Record refusal and any documented propagation delay without exposing tokens.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#session-expiration). Revocation requires evidence that server-side access is no longer accepted, not merely a changed client display. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Server-side invalidation](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L313-L317). Expiry or logout requires actual server-side invalidation; client state alone cannot prove it. This establishes source context only; the target check has not been executed.
