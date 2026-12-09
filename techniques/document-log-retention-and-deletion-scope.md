<!-- catalog
{
  "title": "Document log retention and deletion scope",
  "summary": "Name the actual retention and deletion scope, separately from backups or external collectors.",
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
  "use_when": "Operational logs are kept for a configured duration."
}
-->

# Document log retention and deletion scope

**Use when.** Operational logs are kept for a configured duration.

**Problem.** Retention duration and deletion behavior can differ across active files, archives and external sinks.

**Practice.** Name the actual retention and deletion scope, separately from backups or external collectors.

**Example (illustrative).** A local diagnostic log expires under one policy while a separate archive has its own policy.

**Limits.** Do not shorten or execute retention against production records. Actual legal, contractual and backup obligations may differ. The example is illustrative, not an executed result.

**Result to check.** Use synthetic dated log entries and a disposable retention configuration. Inventory active files, archived files and test collector copies before and after the documented retention operation; distinguish verified deletion from unavailable stores.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#disposal-of-logs). Retention obligations apply to log copies and backups as well as primary records. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Disposal of logs](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L336). Retention applies to copies, extracts and backups as well as active logs; legal and contractual terms may constrain actual policy. This establishes source context only; the target check has not been executed.
