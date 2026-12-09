<!-- catalog
{
  "title": "Document session idle and absolute lifetime",
  "summary": "State actual idle and maximum lifetimes separately where supported and explain the reauthentication route.",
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
  "use_when": "A product uses time-limited authenticated sessions."
}
-->

# Document session idle and absolute lifetime

**Use when.** A product uses time-limited authenticated sessions.

**Problem.** An idle timeout and a maximum session age can expire sessions at different times during a long-running task.

**Practice.** State actual idle and maximum lifetimes separately where supported and explain the reauthentication route.

**Example (illustrative).** An idle test session expires sooner than its absolute maximum lifetime.

**Limits.** Do not run against real accounts. Avoid conflating a client timer, token expiration, refresh policy and server session lifetime. The example is illustrative, not an executed result.

**Result to check.** Configure short, documented fixture lifetimes. Observe expiration after inactivity, then use a separate active session to test the maximum lifetime. Confirm subsequent protected requests require reauthentication.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#automatic-session-expiration). Idle and absolute session deadlines measure different conditions and should be enforced on the server. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Idle, absolute and renewal timeouts](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L321-L335). Idle duration and maximum session duration are independent boundaries; use the project's actual configured values. This establishes source context only; the target check has not been executed.
