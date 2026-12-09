<!-- catalog
{
  "title": "Document Python environment markers",
  "summary": "Explain the actual marker conditions that affect installation and avoid treating every declared dependency as universal.",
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
  "use_when": "Package dependencies are conditional on interpreter or platform."
}
-->

# Document Python environment markers

**Use when.** Package dependencies are conditional on interpreter or platform.

**Problem.** Package dependencies are conditional on interpreter or platform. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain the actual marker conditions that affect installation and avoid treating every declared dependency as universal.

**Example (illustrative).** A dependency is selected only on a supported operating system.

**Limits.** Cross-environment marker evaluation is not execution on the target platform. Record unavailable target environments as untested. The example is illustrative, not an executed result.

**Result to check.** Inspect marker-bearing Requires-Dist entries in the fixture wheel. Evaluate them for the actual documented interpreter and platform configurations, then compare installed dependencies in matching clean test environments.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/dependency-specifiers/#environment-markers). Markers make dependency requirements conditional on the evaluation environment. Live reference; target execution and README adoption remain unverified.
