<!-- catalog
{
  "title": "Document session renewal events",
  "summary": "Name the actual renewal conditions and distinguish renewal from simply extending a display timer.",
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
  "use_when": "A service replaces session identifiers during particular transitions."
}
-->

# Document session renewal events

**Use when.** A service replaces session identifiers during particular transitions.

**Problem.** An application may rotate or renew session identifiers at specific events that change the expected authentication state.

**Practice.** Name the actual renewal conditions and distinguish renewal from simply extending a display timer.

**Example (illustrative).** A test account obtains a fresh session after a documented authentication transition.

**Limits.** Never log or publish raw tokens. A periodic renewal timeout and a privilege-triggered rotation have different applicability and race conditions. The example is illustrative, not an executed result.

**Result to check.** In an isolated synthetic session, perform the documented privilege transition. Compare redacted identifier fingerprints and verify that previous credentials cease working at the documented boundary.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#renew-the-session-id-after-any-privilege-level-change). A privilege transition may require replacing the session identifier; changing display state is not a renewal witness. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Renewal after privilege changes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L273-L277). The reference describes identifier renewal after privilege changes; a UI countdown is not an identifier rotation. This establishes source context only; the target check has not been executed.
