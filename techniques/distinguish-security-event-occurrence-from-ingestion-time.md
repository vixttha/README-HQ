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

**Limits.** Do not interpret clock offset as network delay without additional evidence; avoid real event payloads. The example is illustrative, not an executed result.

**Result to check.** In a synthetic fixture, record a known event time and delay delivery through the documented collector. Compare occurrence and ingestion fields and confirm the reader can distinguish them.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#event-attributes). An event's occurrence and its recording time may differ, especially when records arrive later. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Event attributes: time](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L141-L142). The guide distinguishes when an event occurred from when its log entry was recorded. This establishes source context only; the target check has not been executed.
