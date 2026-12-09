<!-- catalog
{
  "title": "Document WebAssembly host import requirements",
  "summary": "List the required import interface and point to the supported host adapter.",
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
  "use_when": "A module expects functions or memory supplied by the host."
}
-->

# Document WebAssembly host import requirements

**Use when.** A module expects functions or memory supplied by the host.

**Problem.** A binary alone fails to instantiate without its expected imports.

**Practice.** List the required import interface and point to the supported host adapter.

**Example (illustrative).** A demo module receives a logging callback supplied by the JavaScript host.

**Limits.** Match the module, host imports, browser/runtime and response media type. Compilation or file presence does not establish successful instantiation or supported exports. The example is illustrative, not an executed result.

**Result to check.** Instantiate with the documented imports and run a fixture call.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
