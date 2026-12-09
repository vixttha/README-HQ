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

**Limits.** Do not perform real privilege changes. Cached claims, server authorization and renewed identifiers may have different lifetimes; never assume renewal alone enforces authorization. The example is illustrative, not an executed result.

**Result to check.** In a disposable role fixture, confirm initial allowed access, apply an authorized role reduction, and repeat the harmless resource request using the documented refresh or renewal path. Confirm the permission takes effect and record the observed timing.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#renew-the-session-id-after-any-privilege-level-change). Privilege transitions and session renewal need distinct verification; resource permissions must be enforced at the actual request. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Renewal after privilege changes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L273-L277). Identifier renewal and effective resource authorization are separate; neither establishes when a particular target refreshes permission data. This establishes source context only; the target check has not been executed.
