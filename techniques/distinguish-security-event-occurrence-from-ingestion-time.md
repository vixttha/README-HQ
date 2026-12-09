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

**Result to check.** Generate a synthetic event with a controlled timestamp and delay its delivery; inspect the occurrence and ingestion fields independently.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Event attributes: time](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L141-L142). The guide distinguishes when an event occurred from when its log entry was recorded. This establishes source context only; the target check has not been executed.
