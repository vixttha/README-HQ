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

**Problem.** A delayed log delivery can make an event appear to have occurred at ingestion time rather than its recorded occurrence.

**Practice.** Label original and received times separately where the system records both.

**Example (illustrative).** A queued fixture event is ingested later than its creation time.

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Inspect both timestamps after a controlled delivery delay.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
