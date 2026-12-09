<!-- catalog
{
  "title": "Explain base interpreter inheritance boundary",
  "summary": "Identify the base interpreter version and required host installation.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-venv",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A virtual environment depends on a base Python installation."
}
-->

# Explain base interpreter inheritance boundary

**Use when.** A virtual environment depends on a base Python installation.

**Problem.** Readers treat it as an independent Python distribution.

**Practice.** Identify the base interpreter version and required host installation.

**Example (illustrative).** The environment was created with the supported Python version.

**Limits.** Use the documented base Python version and platform. A virtual environment is generally recreated from declared dependencies; activation is optional when invoking its interpreter directly and paths may not be portable. The example is illustrative, not an executed result.

**Result to check.** Compare base and environment interpreter metadata.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/venv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
