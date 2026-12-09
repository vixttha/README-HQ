<!-- catalog
{
  "title": "Distinguish static and dynamic coverage context",
  "summary": "Document the chosen context dimensions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "coverage-context",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Coverage labels can identify a run or a test."
}
-->

# Distinguish static and dynamic coverage context

**Use when.** Coverage labels can identify a run or a test.

**Problem.** Readers confuse environment labels with individual test identity.

**Practice.** Document the chosen context dimensions.

**Example (illustrative).** A platform label combines with test-function context.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the recorded contexts in a sample report.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/contexts.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
