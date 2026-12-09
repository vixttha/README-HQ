<!-- catalog
{
  "title": "Document saved widget state versus live interactivity",
  "summary": "Label the capabilities of the saved display and the live route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "jupyter-reproduction",
    "research-expansion",
    "expansion-v015",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A notebook stores interactive widget output."
}
-->

# Document saved widget state versus live interactivity

**Use when.** A notebook stores interactive widget output.

**Problem.** A saved widget representation can preserve some interactions but does not establish that operations requiring a running kernel remain available.

**Practice.** Label the capabilities of the saved display and the live route.

**Example (illustrative).** A static plot preview is available while a live kernel supports recomputation.

**Limits.** Use a fresh supported kernel, stated working directory and authorized fixtures. Saved outputs or widget state do not establish fresh execution, live interactivity or absence of cell errors. The example is illustrative, not an executed result.

**Result to check.** Inspect the saved notebook metadata for the documented widget-state representation. Open the supported rendered export and test a harmless client-side interaction, then separately exercise an authorized live kernel action that requires recomputation. Record each capability independently.

**Evidence.** [nbconvert 7.17.2 — widget state](https://github.com/jupyter/nbconvert/blob/e681152f214b65387f875aad96a4726994533a0b/docs/source/execute_api.rst). Saved widget metadata can support rendering in selected views; execution and browser behavior are distinct. Commit-pinned v7.17.2 source; target execution and README adoption remain unverified.

**Related technique.** [document fresh kernel execution as notebook witness](document-fresh-kernel-execution-as-notebook-witness.md). Stored widget state may permit some client-side interaction even without a live kernel; the fresh-kernel witness separately establishes actual cell execution and generated output.
