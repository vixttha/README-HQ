<!-- catalog
{
  "title": "State how close a rerun must get",
  "summary": "Specify metric, comparison rule, tolerance and exact invariants before running.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Numerical or stochastic output may differ between valid runs."
}
-->

# State how close a rerun must get

**Use when.** Numerical or stochastic output may differ between valid runs.

**Problem.** Numerical or stochastic output may differ between valid runs. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Specify metric, comparison rule, tolerance and exact invariants before running.

**Example (illustrative).** Illustrative: absolute error at most 0.001; row count must match exactly.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A rerun can be judged with the declared rule.

**Evidence.** Research leads, not a verified reader outcome: [ACM CCS artifact evaluation](https://sigsac.org/ccs/CCS2025/call-for-artifacts/) · [Computational reproduction package guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059663/)
