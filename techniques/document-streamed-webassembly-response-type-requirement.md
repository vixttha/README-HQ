<!-- catalog
{
  "title": "Document streamed WebAssembly response type requirement",
  "summary": "Describe the required response content type and any supported fallback route.",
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
  "use_when": "A browser loader compiles WebAssembly directly from a fetched response."
}
-->

# Document streamed WebAssembly response type requirement

**Use when.** A browser loader compiles WebAssembly directly from a fetched response.

**Problem.** The module file is present but the streaming loader rejects its response metadata.

**Practice.** Describe the required response content type and any supported fallback route.

**Example (illustrative).** The local static server identifies the module with its WebAssembly media type.

**Limits.** Match the module, host imports, browser/runtime and response media type. Compilation or file presence does not establish successful instantiation or supported exports. The example is illustrative, not an executed result.

**Result to check.** Inspect the response and execute the streaming fixture.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
