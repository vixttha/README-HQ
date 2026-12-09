<!-- catalog
{
  "title": "Explain package data inclusion",
  "summary": "Name the included resources and supported lookup route instead of assuming repository-relative paths survive installation.",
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
  "use_when": "Runtime behavior depends on non-code files shipped with a Python package."
}
-->

# Explain package data inclusion

**Use when.** Runtime behavior depends on non-code files shipped with a Python package.

**Problem.** Runtime behavior depends on non-code files shipped with a Python package. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the included resources and supported lookup route instead of assuming repository-relative paths survive installation.

**Example (illustrative).** A shipped data fixture is accessed through the package resource mechanism.

**Limits.** Resource lookup is not a substitute for build configuration that includes the data. Use trusted resource names; account for supported Python API versions. The example is illustrative, not an executed result.

**Result to check.** Inspect the wheel archive for required fixture data. Install outside the source checkout and read the resource through the documented `importlib.resources` API; compare its expected bytes or digest.

**Evidence.** [Official Python packaging reference](https://docs.python.org/3/library/importlib.resources.html). Package resources are accessed through the import system and need not be ordinary filesystem paths. Live reference; target execution and README adoption remain unverified.
