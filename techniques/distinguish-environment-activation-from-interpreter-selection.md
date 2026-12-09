<!-- catalog
{
  "title": "Distinguish environment activation from interpreter selection",
  "summary": "Show direct environment interpreter invocation as a supported alternative.",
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
  "use_when": "Python runs from a virtual environment."
}
-->

# Distinguish environment activation from interpreter selection

**Use when.** Python runs from a virtual environment.

**Problem.** Readers assume activation is mandatory for every invocation.

**Practice.** Show direct environment interpreter invocation as a supported alternative.

**Example (illustrative).** A CI script invokes the environment's Python executable.

**Limits.** Use the documented base Python version and platform. A virtual environment is generally recreated from declared dependencies; activation is optional when invoking its interpreter directly and paths may not be portable. The example is illustrative, not an executed result.

**Result to check.** Inspect the interpreter and installed package locations.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/venv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [document environment activation identity in examples](document-environment-activation-identity-in-examples.md). A Python virtual-environment executable can be invoked directly without shell activation; the Conda record separately identifies which named environment a command actually uses.
