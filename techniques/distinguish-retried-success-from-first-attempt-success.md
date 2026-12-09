<!-- catalog
{
  "title": "Distinguish retried success from first-attempt success",
  "summary": "Report whether a pass required retry and avoid hiding instability inside a final green aggregate.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "browser-testing",
    "research-expansion",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser runner automatically retries failures."
}
-->

# Distinguish retried success from first-attempt success

**Use when.** A browser runner automatically retries failures.

**Problem.** A browser runner automatically retries failures. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Report whether a pass required retry and avoid hiding instability inside a final green aggregate.

**Example (illustrative).** A fixture succeeds only on its second attempt and is labeled accordingly.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect attempt-level results for the named test.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
