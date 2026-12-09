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

**Result to check.** Compare generated event timestamps with the documented time representation.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
