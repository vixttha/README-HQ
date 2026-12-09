<!-- catalog
{
  "title": "Document security log event schema",
  "summary": "Name stable event fields and their meaning without exposing secret values or private payloads.",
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
  "use_when": "A security log is consumed by operators or tooling."
}
-->

# Document security log event schema

**Use when.** A security log is consumed by operators or tooling.

**Problem.** Inconsistent security-event fields can make automated investigation unable to identify actions, actors or outcomes.

**Practice.** Name stable event fields and their meaning without exposing secret values or private payloads.

**Example (illustrative).** A test event contains timestamp, event type and a nonsecret actor reference.

**Limits.** Document fields the implementation actually provides, not a universal OWASP schema. Avoid passwords, raw tokens and private payloads. The example is illustrative, not an executed result.

**Result to check.** Emit a synthetic event with known actor, action, target, time and result. Compare the actual field names, types and missing-value behavior with the documented schema; inspect the output for sensitive values.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#event-attributes). Security-event fields need stable meaning and sufficient context for interpretation. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Event attributes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L132-L165). The guide distinguishes actor, event, timing and outcome fields; examples must exclude secrets and unnecessary personal data. This establishes source context only; the target check has not been executed.
