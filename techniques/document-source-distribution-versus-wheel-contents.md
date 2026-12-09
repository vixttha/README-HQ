<!-- catalog
{
  "title": "Document source distribution versus wheel contents",
  "summary": "Describe what a source archive contains and what the installed wheel actually includes.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "python-packaging",
    "research-expansion",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A package publishes different build artifact types."
}
-->

# Document source distribution versus wheel contents

**Use when.** A package publishes different build artifact types.

**Problem.** A package publishes different build artifact types. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe what a source archive contains and what the installed wheel actually includes.

**Example (illustrative).** A source archive includes build inputs not installed with the runtime wheel.

**Limits.** Repository files, source archive contents and wheel contents need not match. Do not assume a successful editable install proves the released wheel works. The example is illustrative, not an executed result.

**Result to check.** Build both artifact types in a disposable checkout, list the tar and wheel archive members without extracting untrusted content, install the wheel outside the checkout, and verify required modules and resources are present.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/discussions/package-formats/). Source distributions and wheels serve different build and installation roles. Live reference; target execution and README adoption remain unverified.
