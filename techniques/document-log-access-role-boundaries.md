<!-- catalog
{
  "title": "Document log access role boundaries",
  "summary": "Identify authorized reader roles and the supported redacted sharing route without publishing real logs.",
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
  "use_when": "Logs can expose sensitive operational context."
}
-->

# Document log access role boundaries

**Use when.** Logs can expose sensitive operational context.

**Problem.** Access to logs may expose sensitive operational or personal data if readers assume all roles have equal permissions.

**Practice.** Identify authorized reader roles and the supported redacted sharing route without publishing real logs.

**Example (illustrative).** An operator can inspect a protected log while ordinary users receive a bounded diagnostic reference.

**Limits.** Reading logs is not necessarily permission to export or delete them. Never publish raw operational records. The example is illustrative, not an executed result.

**Result to check.** Create a disposable log fixture with synthetic entries. Compare an authorized reader and a restricted test identity; confirm the denied route and inspect a redacted export before sharing.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#protection). Access to log data must be controlled, and disclosure of sensitive material must be considered. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Protection of log access](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L316). The guide discusses monitoring access to logs; actual role permissions require target-specific verification. This establishes source context only; the target check has not been executed.
