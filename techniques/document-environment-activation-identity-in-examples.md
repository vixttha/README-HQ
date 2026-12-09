<!-- catalog
{
  "title": "Document environment activation identity in examples",
  "summary": "Name the intended environment and include a small interpreter or package identity check.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "conda-environments",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A machine contains multiple Conda environments."
}
-->

# Document environment activation identity in examples

**Use when.** A machine contains multiple Conda environments.

**Problem.** A reader executes commands in a different environment from the one created.

**Practice.** Name the intended environment and include a small interpreter or package identity check.

**Example (illustrative).** The reader activates analysis-demo before running the fixture.

**Limits.** Use the actual supported shell and Conda version. Activation changes shell environment and may invoke configured scripts; do not activate an untrusted environment. A displayed name alone is not proof of the interpreter or installed dependencies. The example is illustrative, not an executed result.

**Result to check.** Create two disposable environments with distinct names. Activate the intended fixture using the supported shell; inspect `conda info --envs` and the Python interpreter path using `python -c "import sys; print(sys.executable)"`. Repeat for the alternate environment and verify the documented identity check detects the difference.

**Evidence.** [Conda environment management](https://docs.conda.io/projects/conda/en/24.7.x/user-guide/tasks/manage-environments.html). The guide describes activation and identifying the current environment in the environment list. Edition-specific source inspected; target execution and README adoption remain unverified.

**Related technique.** [distinguish environment activation from interpreter selection](distinguish-environment-activation-from-interpreter-selection.md). This Conda specialization concerns named environment identity and effective interpreter after activation; direct interpreter selection is a separate Python venv technique.
