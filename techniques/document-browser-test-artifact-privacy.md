<!-- catalog
{
  "title": "Document browser test artifact privacy",
  "summary": "Identify safe synthetic fixtures and the authorized retention route before sharing browser artifacts.",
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
  "use_when": "A trace or screenshot can include private test state."
}
-->

# Document browser test artifact privacy

**Use when.** A trace or screenshot can include private test state.

**Problem.** Traces, screenshots or saved browser state may capture private fixture data or authentication material.

**Practice.** Identify safe synthetic fixtures and the authorized retention route before sharing browser artifacts.

**Example (illustrative).** A disposable test uses fictional content and no real session state in public evidence.

**Limits.** Do not upload real account state, credentials, private URLs or sensitive screenshots to public CI. A trace may reveal more than the screenshot alone. The example is illustrative, not an executed result.

**Result to check.** Generate a trace using a synthetic fixture, inspect its snapshots and network metadata for sensitive values, and verify the artifact retention and access policy before sharing. Use a redacted or regenerated fixture if inspection fails.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/trace-viewer). Traces can include snapshots, network details and action logs that expose test data. Live reference; target execution and README adoption remain unverified.
