<!-- catalog
{
  "title": "Explain replay token version dependence",
  "summary": "State relevant framework version and preserve a human-readable input when possible.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "hypothesis-replay",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A framework reports an opaque failure replay value."
}
-->

# Explain replay token version dependence

**Use when.** A framework reports an opaque failure replay value.

**Problem.** Readers assume it remains compatible indefinitely.

**Practice.** State relevant framework version and preserve a human-readable input when possible.

**Example (illustrative).** A replay blob is accompanied by the failing input and version.

**Limits.** Keep a minimized readable failing input whenever possible. Replay blobs and the example database depend on framework and test settings; cache presence is not durable regression coverage. The example is illustrative, not an executed result.

**Result to check.** Replay using the recorded environment.

**Evidence.** [Primary research lead](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
