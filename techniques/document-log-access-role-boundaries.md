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

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Use two disposable test roles with different log access; assert allowed and denied reads, and inspect a redacted export for secret leakage.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Protection of log access](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L316). The guide discusses monitoring access to logs; actual role permissions require target-specific verification. This establishes source context only; the target check has not been executed.
