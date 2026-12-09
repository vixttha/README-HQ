<!-- catalog
{
  "title": "Document metadata interpreter constraints",
  "summary": "State the declared interpreter constraint separately from the narrower tested runtime matrix.",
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
  "use_when": "A package declares supported Python versions in metadata."
}
-->

# Document metadata interpreter constraints

**Use when.** A package declares supported Python versions in metadata.

**Problem.** A package declares supported Python versions in metadata. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State the declared interpreter constraint separately from the narrower tested runtime matrix.

**Example (illustrative).** Metadata permits a version range while CI covers named versions.

**Limits.** A declared range does not guarantee every interpreter or platform combination works. Do not bypass installer compatibility checks to manufacture a pass. The example is illustrative, not an executed result.

**Result to check.** Inspect the wheel's Requires-Python value and enumerate actual CI interpreter versions. In disposable environments test installation at a supported boundary and a rejected interpreter version where available; record missing environments as untested.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#requires-python). Requires-Python declares interpreter compatibility; the tested matrix is separate evidence. Live reference; target execution and README adoption remain unverified.
