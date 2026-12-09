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

**Limits.** Retries can hide instability and change worker state. Do not infer deterministic success from a retry-assisted outcome. The example is illustrative, not an executed result.

**Result to check.** Inspect the fixture report's per-attempt results and categorize each as first-pass, flaky or failed. Retain the initial diagnostic and retry count; use the documented flaky-test policy rather than reporting only the final green result.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/test-retries). A test that fails initially but passes on retry is classified separately from an initial pass. Live reference; target execution and README adoption remain unverified.
