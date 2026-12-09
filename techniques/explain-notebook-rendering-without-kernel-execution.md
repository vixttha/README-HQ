<!-- catalog
{
  "title": "Explain notebook rendering without kernel execution",
  "summary": "Label saved rendering separately from execution evidence.",
  "tasks": [
    "handoff",
    "navigation"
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
  "use_when": "A repository displays saved notebook outputs."
}
-->

# Explain notebook rendering without kernel execution

**Use when.** A repository displays saved notebook outputs.

**Problem.** Readers assume displayed outputs were freshly executed.

**Practice.** Label saved rendering separately from execution evidence.

**Example (illustrative).** A notebook preview shows previously stored cells.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run it in a documented clean environment to verify outputs.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
