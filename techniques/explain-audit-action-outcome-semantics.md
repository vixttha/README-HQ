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

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Emit three synthetic actions with allowed, denied and deferred outcomes where supported; verify the result status matches the actual operation.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Result status](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L165). An event may record success, failure or a deferred outcome; an attempt is not necessarily a completed change. This establishes source context only; the target check has not been executed.
