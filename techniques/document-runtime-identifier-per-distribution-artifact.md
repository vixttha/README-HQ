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

**Result to check.** For each synthetic distribution artifact, inspect the exact publish invocation and build metadata for RuntimeIdentifier, target framework and publish mode. Match these with its named OS/architecture and run only the artifact appropriate to a disposable supported target.

**Evidence.** [Microsoft .NET RID catalog](https://learn.microsoft.com/en-us/dotnet/core/rid-catalog). Runtime identifiers select target-platform assets and can be set in project or command-line configuration. Live reference; target execution and README adoption remain unverified.

**Related technique.** [publish release asset naming selection rules](publish-release-asset-naming-selection-rules.md). This specialization maps the actual .NET publish RuntimeIdentifier and build metadata; the general record explains how a reader chooses among named release downloads.
