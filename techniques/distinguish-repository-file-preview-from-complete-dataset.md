<!-- catalog
{
  "title": "Distinguish repository file preview from complete dataset",
  "summary": "State preview limitations and provide a full-data inspection route.",
  "tasks": [
    "handoff",
    "navigation",
    "demo"
  ],
  "tags": [
    "github-rendering",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A host renders a limited view of a data file."
}
-->

# Distinguish repository file preview from complete dataset

**Use when.** A host renders a limited view of a data file.

**Problem.** Readers assume every row is visible in the preview.

**Practice.** State preview limitations and provide a full-data inspection route.

**Example (illustrative).** A large CSV is viewed locally for complete analysis.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare preview coverage with the downloaded fixture.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
