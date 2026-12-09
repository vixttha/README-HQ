<!-- catalog
{
  "title": "Document virtual environment recreation over directory relocation",
  "summary": "Explain recreation from dependency declarations rather than promising portability.",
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
  "use_when": "A project uses a local virtual environment."
}
-->

# Document virtual environment recreation over directory relocation

**Use when.** A project uses a local virtual environment.

**Problem.** Users copy it between machines and encounter absolute path references.

**Practice.** Explain recreation from dependency declarations rather than promising portability.

**Example (illustrative).** A fresh checkout recreates its local environment.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Recreate the environment and run the smoke test.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/venv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
