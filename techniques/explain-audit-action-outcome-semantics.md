<!-- catalog
{
  "title": "Explain audit action outcome semantics",
  "summary": "State how the event distinguishes attempted, denied and completed actions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An audit event may record an attempt rather than a completed change."
}
-->

# Explain audit action outcome semantics

**Use when.** An audit event may record an attempt rather than a completed change.

**Problem.** A request recorded as attempted may be mistaken for a successful action when outcome semantics are unspecified.

**Practice.** State how the event distinguishes attempted, denied and completed actions.

**Example (illustrative).** A denied fixture write appears as a denied attempt, not a successful mutation.

**Limits.** A recorded attempt is not proof that state changed. Do not infer success from the presence of an audit record alone. The example is illustrative, not an executed result.

**Result to check.** Run harmless synthetic allowed and denied operations plus an intentionally failed fixture operation. Compare emitted status and reason fields to the observed outcome; distinguish attempted actions from completed changes.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#event-attributes). Event action and result status describe different aspects of an interaction. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Result status](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L165). An event may record success, failure or a deferred outcome; an attempt is not necessarily a completed change. This establishes source context only; the target check has not been executed.
