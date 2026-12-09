<!-- catalog
{
  "title": "Document WebAssembly module compilation versus instantiation",
  "summary": "Separate module preparation from instantiation and identify the returned object used in the example.",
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
  "use_when": "An application loads a compiled WebAssembly module."
}
-->

# Document WebAssembly module compilation versus instantiation

**Use when.** An application loads a compiled WebAssembly module.

**Problem.** Readers confuse compiled code with a ready instance containing imported runtime state.

**Practice.** Separate module preparation from instantiation and identify the returned object used in the example.

**Example (illustrative).** The loader compiles a reusable module and creates an instance for each fixture.

**Limits.** Match the module, host imports, browser/runtime and response media type. Compilation or file presence does not establish successful instantiation or supported exports. The example is illustrative, not an executed result.

**Result to check.** Instantiate twice and inspect the intended independent instance behavior.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
