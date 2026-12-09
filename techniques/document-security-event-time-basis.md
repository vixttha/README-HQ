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

**Problem.** Security records may originate in different clocks or time zones. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the timestamp basis and known synchronization or precision limits.

**Example (illustrative).** A fixture event records UTC time with explicit precision.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare generated event timestamps with the documented time representation.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
