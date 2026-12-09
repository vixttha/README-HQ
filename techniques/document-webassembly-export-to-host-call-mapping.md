<!-- catalog
{
  "title": "Document WebAssembly export to host call mapping",
  "summary": "List the intended exported function names and any adapter required by the binding.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "wasm-loading",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A host application invokes exported WebAssembly functions."
}
-->

# Document WebAssembly export to host call mapping

**Use when.** A host application invokes exported WebAssembly functions.

**Problem.** Readers assume every source function becomes publicly callable.

**Practice.** List the intended exported function names and any adapter required by the binding.

**Example (illustrative).** The example host calls the exported calculate function through its instance.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect exports and run the documented fixture invocation.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
