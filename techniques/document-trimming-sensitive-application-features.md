<!-- catalog
{
  "title": "Document trimming-sensitive application features",
  "summary": "Identify the functionality validated with trimming and route incompatible use to an untrimmed build.",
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
  "use_when": "A published application removes unused managed code."
}
-->

# Document trimming-sensitive application features

**Use when.** A published application removes unused managed code.

**Problem.** Reflection-based integrations can differ from an untrimmed build.

**Practice.** Identify the functionality validated with trimming and route incompatible use to an untrimmed build.

**Example (illustrative).** A reflective extension is supported only in the untrimmed artifact.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Run the extension check for each advertised artifact.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
