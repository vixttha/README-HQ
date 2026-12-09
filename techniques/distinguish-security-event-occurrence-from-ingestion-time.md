<!-- catalog
{
  "title": "Distinguish security event occurrence from ingestion time",
  "summary": "Label original and received times separately where the system records both.",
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
  "use_when": "A log collector receives events after their original occurrence."
}
-->

# Distinguish security event occurrence from ingestion time

**Use when.** A log collector receives events after their original occurrence.

**Problem.** A log collector receives events after their original occurrence. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Label original and received times separately where the system records both.

**Example (illustrative).** A queued fixture event is ingested later than its creation time.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect both timestamps after a controlled delivery delay.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
