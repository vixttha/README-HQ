<!-- catalog
{
  "title": "Document hosted documentation job override scope",
  "summary": "Name customized jobs and what built-in behavior they replace.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "readthedocs-build",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A hosted build replaces or extends default build jobs."
}
-->

# Document hosted documentation job override scope

**Use when.** A hosted build replaces or extends default build jobs.

**Problem.** A maintainer expects the default build command to run when it is overridden.

**Practice.** Name customized jobs and what built-in behavior they replace.

**Example (illustrative).** A custom preprocessing step runs before the configured docs generator.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Read the actual job logs and confirm the expected execution sequence.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/config-file/v2.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
