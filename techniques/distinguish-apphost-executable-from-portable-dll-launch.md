<!-- catalog
{
  "title": "Distinguish apphost executable from portable dll launch",
  "summary": "Give the supported launch command for each distributed form.",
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
  "use_when": "A .NET package includes different launch entry points."
}
-->

# Distinguish apphost executable from portable dll launch

**Use when.** A .NET package includes different launch entry points.

**Problem.** Readers invoke the wrong file or assume a launcher is portable.

**Practice.** Give the supported launch command for each distributed form.

**Example (illustrative).** Run dotnet Example.dll for the portable form and the native launcher for its platform.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Execute each documented entry point on its supported platform.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
