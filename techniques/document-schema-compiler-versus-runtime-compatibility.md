<!-- catalog
{
  "title": "Document schema compiler versus runtime compatibility",
  "summary": "Identify the supported compiler/runtime pairing and regeneration route.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "protobuf-schema",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Generated message bindings depend on compiler and runtime versions."
}
-->

# Document schema compiler versus runtime compatibility

**Use when.** Generated message bindings depend on compiler and runtime versions.

**Problem.** A schema compiles but its generated code is incompatible with the installed runtime.

**Practice.** Identify the supported compiler/runtime pairing and regeneration route.

**Example (illustrative).** Generated files record their compiler release beside the runtime dependency.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Regenerate a fixture and run the supported runtime round-trip.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
