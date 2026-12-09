<!-- catalog
{
  "title": "Document single-file extraction assumptions",
  "summary": "Describe whether the chosen build extracts native components and which environment matters.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "dotnet-deployment",
    "research-expansion",
    "expansion-v014",
    "dotnet",
    "csharp"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An executable bundles dependencies in one file."
}
-->

# Document single-file extraction assumptions

**Use when.** An executable bundles dependencies in one file.

**Problem.** A reader assumes execution never writes temporary files.

**Practice.** Describe whether the chosen build extracts native components and which environment matters.

**Example (illustrative).** A locked-down host may need a writable extraction directory.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Launch the artifact under the documented filesystem restrictions.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
