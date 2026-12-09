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

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** In a test environment with shortened configured timeouts, exercise inactivity and continuous activity separately; verify expiry and the reauthentication route.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Idle, absolute and renewal timeouts](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L321-L335). Idle duration and maximum session duration are independent boundaries; use the project's actual configured values. This establishes source context only; the target check has not been executed.
