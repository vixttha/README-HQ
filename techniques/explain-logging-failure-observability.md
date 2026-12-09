<!-- catalog
{
  "title": "Explain logging failure observability",
  "summary": "Describe actual detection or fallback behavior and avoid treating missing logs as proof of no events.",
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
  "use_when": "An application may fail to persist or deliver a log."
}
-->

# Explain logging failure observability

**Use when.** An application may fail to persist or deliver a log.

**Problem.** A failed log write can hide important evidence even while the application continues to process requests.

**Practice.** Describe actual detection or fallback behavior and avoid treating missing logs as proof of no events.

**Example (illustrative).** A disposable unavailable destination produces a documented logging diagnostic.

**Limits.** Do not disrupt production logging or fill a real disk. Missing records do not prove that an operation never occurred. The example is illustrative, not an executed result.

**Result to check.** In a disposable fixture, simulate an unavailable log sink or denied test-file write using the documented mechanism. Observe the application result and the supported health, error or fallback signal; record whether the event was retained.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#verification). A logging failure can be tested separately from the application operation it describes. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Verification](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L246-L258). The guide explicitly recommends testing logging failures; application success does not prove log delivery. This establishes source context only; the target check has not been executed.
