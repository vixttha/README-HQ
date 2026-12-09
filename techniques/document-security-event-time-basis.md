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

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Compare timestamp format and clock basis for synthetic events across two test components and note any measured skew.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Clock synchronization](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L238). The guide recommends clock synchronization; actual timestamp precision, zone and known skew remain implementation-specific. This establishes source context only; the target check has not been executed.
