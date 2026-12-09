<!-- catalog
{
  "title": "Document structurally partial branch treatment",
  "summary": "Explain the specific unreachable transition and justification for exclusions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "coverage-branch",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A coverage tool flags an intentionally partial branch."
}
-->

# Document structurally partial branch treatment

**Use when.** A coverage tool flags an intentionally partial branch.

**Problem.** Readers cannot tell whether a suppression is justified.

**Practice.** Explain the specific unreachable transition and justification for exclusions.

**Example (illustrative).** A bounded loop has a deliberate non-exiting path.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Review the exclusion against source and tests.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/branch.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
