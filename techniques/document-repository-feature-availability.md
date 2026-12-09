<!-- catalog
{
  "title": "Document repository feature availability",
  "summary": "Link only enabled discussion, issue or other support surfaces and provide an actual fallback when unavailable.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "repository-discovery",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A README routes users to host-specific repository features."
}
-->

# Document repository feature availability

**Use when.** A README routes users to host-specific repository features.

**Problem.** A README link to disabled issues, discussions or another unavailable feature leaves readers without a support route.

**Practice.** Link only enabled discussion, issue or other support surfaces and provide an actual fallback when unavailable.

**Example (illustrative).** A project with discussions disabled points to its supported issue or external support route.

**Limits.** Compare the actual repository settings, enabled features and published destinations. Do not assume that a similarly named fork, owner profile or template has the same support policy. The illustrative example is not an executed result.

**Result to check.** Inspect the actual repository metadata and advertised Issues and Discussions routes using read-only access. Compare their availability with the README, and follow the actual documented fallback if a feature is disabled. Do not create an issue or discussion for the check.

**Evidence.** [GitHub feature configuration](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository). Repository features can be enabled or disabled independently. Live source inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Disabling issues](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/disabling-issues). GitHub documents that Issues can be disabled or restricted; check Discussions separately and provide a real fallback. Live reference. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.

**Related technique.** [support and issue route](support-and-issue-route.md). This host-specific check establishes whether a repository feature is actually enabled; the general support route identifies the appropriate channel and information for the reader.
