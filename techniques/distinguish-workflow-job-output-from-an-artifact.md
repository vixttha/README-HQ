<!-- catalog
{
  "title": "Distinguish workflow job output from an artifact",
  "summary": "Name which results are short job outputs and which are uploaded artifacts with separate retrieval.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "workflow-ci",
    "research-expansion",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A downstream workflow consumes values or retained files."
}
-->

# Distinguish workflow job output from an artifact

**Use when.** A downstream workflow consumes values or retained files.

**Problem.** A reader can try to retrieve a transient named output as a file or expect an uploaded file to be directly available as a downstream job value.

**Practice.** Name which results are short job outputs and which are uploaded artifacts with separate retrieval.

**Example (illustrative).** A digest is passed as an output while a binary is retained as an artifact.

**Limits.** Do not put secrets or large file contents in job outputs. Artifact availability depends on upload, access and retention. The example is illustrative, not an executed result.

**Result to check.** In a disposable workflow, inspect a nonsecret job output consumed via needs and a separate uploaded test file. Verify the downstream value and the retrieved artifact's digest independently.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs). Job outputs convey named values to downstream jobs; retained files are workflow artifacts. Live reference; target execution and README adoption remain unverified.

**Related technique.** [show how another workflow consumes an output](show-how-another-workflow-consumes-an-output.md). This technique distinguishes value transport from file retention; the general consumer example demonstrates the concrete handoff after a transport has been selected.
