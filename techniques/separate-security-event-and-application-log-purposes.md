<!-- catalog
{
  "title": "Separate security event and application log purposes",
  "summary": "Identify which events belong to the security or audit stream and which are ordinary application diagnostics.",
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
  "use_when": "A system produces logs for several audiences."
}
-->

# Separate security event and application log purposes

**Use when.** A system produces logs for several audiences.

**Problem.** Ordinary application diagnostics may not contain the accountability and event detail required for security investigation.

**Practice.** Identify which events belong to the security or audit stream and which are ordinary application diagnostics.

**Example (illustrative).** A rejected sign-in event and a nonsecurity UI warning have different documented destinations.

**Limits.** Do not assume separate purposes require separate physical files, nor treat debug logging as a complete audit history. The example is illustrative, not an executed result.

**Result to check.** Emit a synthetic application diagnostic and a synthetic access-control event. Inspect their documented categories, destinations and applicable access rules; confirm readers can find the correct stream.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#purpose). Operational diagnostics and security-event analysis have different intended uses, even when they share storage. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Purpose of logging](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L39). Security logs and ordinary operational or audit streams may serve different purposes and require different controls. This establishes source context only; the target check has not been executed.
