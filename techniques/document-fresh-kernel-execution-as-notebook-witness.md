<!-- catalog
{
  "title": "Document fresh kernel execution as notebook witness",
  "summary": "Specify a fresh kernel execution route and its expected final artifact.",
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
  "use_when": "A saved notebook may depend on state from earlier interactive execution."
}
-->

# Document fresh kernel execution as notebook witness

**Use when.** A saved notebook may depend on state from earlier interactive execution.

**Problem.** A visible result does not prove that the notebook runs in source order.

**Practice.** Specify a fresh kernel execution route and its expected final artifact.

**Example (illustrative).** A disposable notebook copy runs all cells in order and saves the result.

**Limits.** Use a fresh supported kernel, stated working directory and authorized fixtures. Saved outputs or widget state do not establish fresh execution, live interactivity or absence of cell errors. The example is illustrative, not an executed result.

**Result to check.** In an isolated trusted notebook fixture, record the kernel, dependency versions and working directory. Run the documented fresh execution route (for example, `jupyter nbconvert --to notebook --execute fixture.ipynb --output executed.ipynb`), inspect cell errors and compare the separately saved output with the stated invariant. Preserve the original notebook.

**Evidence.** [nbconvert 7.17.2 — executing notebooks](https://github.com/jupyter/nbconvert/blob/e681152f214b65387f875aad96a4726994533a0b/docs/source/execute_api.rst). The tool can execute input cells and save a separate notebook with results. Commit-pinned v7.17.2 source; target execution and README adoption remain unverified.

**Related technique.** [explain notebook rendering without kernel execution](explain-notebook-rendering-without-kernel-execution.md). A clean execution witness is more than viewing stored results; use the host-rendering technique separately when only the preview is being documented.
