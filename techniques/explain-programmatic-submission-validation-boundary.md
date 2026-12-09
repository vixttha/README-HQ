<!-- catalog
{
  "title": "Explain programmatic submission validation boundary",
  "summary": "Specify whether the chosen submission path invokes constraint validation.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "html-validation",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Code submits a form through different browser APIs."
}
-->

# Explain programmatic submission validation boundary

**Use when.** Code submits a form through different browser APIs.

**Problem.** A programmatic submission path can bypass normal constraint validation.

**Practice.** Specify whether the chosen submission path invokes constraint validation.

**Example (illustrative).** A test uses requestSubmit for ordinary validation behavior.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare invalid fixture behavior across supported paths.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
