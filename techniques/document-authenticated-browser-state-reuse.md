<!-- catalog
{
  "title": "Document authenticated browser state reuse",
  "summary": "Explain the actual setup route, isolation and sensitive nature of the state file; use test identities.",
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
  "use_when": "A test can load retained authentication state."
}
-->

# Document authenticated browser state reuse

**Use when.** A test can load retained authentication state.

**Problem.** A saved authentication state file may be stale, sensitive or scoped to a different test account.

**Practice.** Explain the actual setup route, isolation and sensitive nature of the state file; use test identities.

**Example (illustrative).** A disposable account state is reused by a configured project and never published.

**Limits.** Treat stored authentication state as sensitive; do not reuse production sessions. Sharing one account may be unsuitable for tests that change server-side state. The example is illustrative, not an executed result.

**Result to check.** Use a dedicated synthetic account in an isolated test environment. Generate the state through the documented setup, verify the authenticated target action in a fresh context, and ensure the state file is excluded from source and public artifacts.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/auth). Reusable browser authentication state may include credentials capable of impersonating the test account. Live reference; target execution and README adoption remain unverified.
