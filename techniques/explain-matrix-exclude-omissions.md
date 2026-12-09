<!-- catalog
{
  "title": "Explain matrix exclude omissions",
  "summary": "State excluded combinations and their rationale.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "actions-matrix",
    "research-expansion",
    "expansion-v0110",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A workflow intentionally removes incompatible pairs."
}
-->

# Explain matrix exclude omissions

**Use when.** A workflow intentionally removes incompatible pairs.

**Problem.** A missing job is mistaken for an accidental verification gap.

**Practice.** State excluded combinations and their rationale.

**Example (illustrative).** One operating system does not support a specified runtime.

**Limits.** Inspect the generated job list and each actual result. Matrix declarations, parallel limits and aggregate status do not prove every intended combination ran. The example is illustrative, not an executed result.

**Result to check.** Inspect the generated job list and exclusions.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
