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

**Limits.** Do not interpret multiple tabs as independent authenticated sessions by default. Use only synthetic identities and record device or client scope. The example is illustrative, not an executed result.

**Result to check.** Sign into a disposable test account in two isolated contexts. Check whether the first remains active, is replaced, or requires a choice, and compare with the documented session management controls.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#simultaneous-session-logons). Simultaneous sign-in is a product policy choice, not a universal session behavior. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Simultaneous logons](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L441-L443). The permitted concurrent session behavior is an application decision, not a universal rule. This establishes source context only; the target check has not been executed.
