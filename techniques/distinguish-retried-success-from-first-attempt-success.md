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

**Problem.** A green result after retry can conceal a flaky first attempt and misrepresent reliability.

**Practice.** Report whether a pass required retry and avoid hiding instability inside a final green aggregate.

**Example (illustrative).** A fixture succeeds only on its second attempt and is labeled accordingly.

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect attempt-level results for the named test.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
