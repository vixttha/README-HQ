<!-- catalog
{
  "title": "Document security event time basis",
  "summary": "Identify the timestamp basis and known synchronization or precision limits.",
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
  "use_when": "Security records may originate in different clocks or time zones."
}
-->

# Document security event time basis

**Use when.** Security records may originate in different clocks or time zones.

**Problem.** Unstated clock source and time zone can prevent reliable event correlation across systems.

**Practice.** Identify the timestamp basis and known synchronization or precision limits.

**Example (illustrative).** A fixture event records UTC time with explicit precision.

**Limits.** Do not claim precise event ordering across independent clocks unless their synchronization and precision support it. The example is illustrative, not an executed result.

**Result to check.** Inspect the synthetic event's time format, timezone or offset, precision and source clock. Compare records from two controlled clocks and record the known offset or uncertainty without silently rewriting original timestamps.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#event-collection). Clock synchronization and timestamp confidence affect interpretation across systems. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Clock synchronization](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L238). The guide recommends clock synchronization; actual timestamp precision, zone and known skew remain implementation-specific. This establishes source context only; the target check has not been executed.
