<!-- catalog
{
  "title": "Distinguish bundled and host-provided dotnet runtime",
  "summary": "State whether each artifact requires a separately installed runtime.",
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
  "use_when": "A .NET application has several publishing modes."
}
-->

# Distinguish bundled and host-provided dotnet runtime

**Use when.** A .NET application has several publishing modes.

**Problem.** A user downloads a build requiring a runtime absent from the machine.

**Practice.** State whether each artifact requires a separately installed runtime.

**Example (illustrative).** The portable DLL requires a compatible runtime; the self-contained bundle includes one.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Launch each artifact on an appropriate clean target.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
