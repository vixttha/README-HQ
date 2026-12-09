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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the explicit case after fixing the bug.

**Evidence.** [Primary research lead](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
