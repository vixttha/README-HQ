<!-- catalog
{
  "title": "Distinguish breaking change footer from ordinary description",
  "summary": "Show accepted breaking-change markers and migration detail.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "conventional-commits",
    "research-expansion",
    "expansion-v0110",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Structured commit parsing recognizes breaking markers."
}
-->

# Distinguish breaking change footer from ordinary description

**Use when.** Structured commit parsing recognizes breaking markers.

**Problem.** A natural-language warning is missed by automation.

**Practice.** Show accepted breaking-change markers and migration detail.

**Example (illustrative).** A commit records a breaking footer and replacement command.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Parse the example using project tooling.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
