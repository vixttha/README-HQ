<!-- catalog
{
  "title": "Document runtime identifier per distribution artifact",
  "summary": "Map each file to the runtime identifier, OS and architecture.",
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
  "use_when": "A .NET release publishes platform-specific binaries."
}
-->

# Document runtime identifier per distribution artifact

**Use when.** A .NET release publishes platform-specific binaries.

**Problem.** An architecture mismatch looks like a broken executable.

**Practice.** Map each file to the runtime identifier, OS and architecture.

**Example (illustrative).** example-linux-arm64 targets a 64-bit ARM Linux environment.

**Limits.** Match target framework, runtime identifier, operating system and publish mode. Self-contained, framework-dependent, trimmed and native AOT artifacts have different prerequisites and supported behavior. The example is illustrative, not an executed result.

**Result to check.** Match the selected artifact to the test machine runtime.

**Evidence.** [Primary research lead](https://learn.microsoft.com/en-us/dotnet/core/deploying/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
