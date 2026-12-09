<!-- catalog
{
  "title": "Explain notebook rendering without kernel execution",
  "summary": "Label saved rendering separately from execution evidence.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "github-rendering",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A repository displays saved notebook outputs."
}
-->

# Explain notebook rendering without kernel execution

**Use when.** A repository displays saved notebook outputs.

**Problem.** Readers assume displayed outputs were freshly executed.

**Practice.** Label saved rendering separately from execution evidence.

**Example (illustrative).** A notebook preview shows previously stored cells.

**Limits.** Check the actual host renderer and supported file type. A static preview is not execution, validation of all bytes or proof that every data row is shown. The example is illustrative, not an executed result.

**Result to check.** Open the exact notebook revision in the target host preview; compare the displayed cells with the stored output and identify whether the view supports kernel execution. If fresh execution is claimed, inspect a separately retained clean-run result rather than inferring it from the preview.

**Evidence.** [GitHub Docs — working with Jupyter Notebook files](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files#working-with-jupyter-notebook-files-on-github). The repository view renders notebooks statically and does not support their full interactive behavior. Live reference; target execution and README adoption remain unverified.

**Related technique.** [Link both a notebook preview and a runnable notebook](link-both-a-notebook-preview-and-a-runnable-notebook.md). The linked technique supplies navigation routes; this record prevents a static preview from being treated as an executed witness.

**Related technique.** [document fresh kernel execution as notebook witness](document-fresh-kernel-execution-as-notebook-witness.md). The host preview record concerns whether displayed cells are static; the fresh-kernel record concerns running the exact notebook in a clean execution environment.
