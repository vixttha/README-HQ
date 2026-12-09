<!-- catalog
{
  "title": "Preserve minimized property test counterexample",
  "summary": "Record the smallest reported failing input as a regression fixture.",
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
  "use_when": "A generated input exposes a failure."
}
-->

# Preserve minimized property test counterexample

**Use when.** A generated input exposes a failure.

**Problem.** A later run may not rediscover the same case immediately.

**Practice.** Record the smallest reported failing input as a regression fixture.

**Example (illustrative).** A two-element list reproduces a sorting bug.

**Limits.** Keep a minimized readable failing input whenever possible. Replay blobs and the example database depend on framework and test settings; cache presence is not durable regression coverage. The example is illustrative, not an executed result.

**Result to check.** Run the explicit case after fixing the bug.

**Evidence.** [Primary research lead](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
