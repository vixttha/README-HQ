<!-- catalog
{
  "title": "Document native AOT compatibility exclusions",
  "summary": "Name unsupported or modified functionality and link the managed alternative.",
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
  "use_when": "A release offers native ahead-of-time compilation."
}
-->

# Document native AOT compatibility exclusions

**Use when.** A release offers native ahead-of-time compilation.

**Problem.** Readers assume dynamically loaded code behaves like the managed build.

**Practice.** Name unsupported or modified functionality and link the managed alternative.

**Example (illustrative).** The native build excludes a dynamic plug-in route supported by the managed build.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Test the advertised native functionality and the alternative route.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
