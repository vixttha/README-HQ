<!-- catalog
{
  "title": "Label which benchmark results can be compared",
  "summary": "Group measurements by rule set, baseline, workload and quality target.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Benchmark results use different eligibility or evaluation rules."
}
-->

# Label which benchmark results can be compared

**Use when.** Benchmark results use different eligibility or evaluation rules.

**Problem.** Benchmark results use different eligibility or evaluation rules. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Group measurements by rule set, baseline, workload and quality target.

**Example (illustrative).** Illustrative: fixed-model and unrestricted-model results have separate tables.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** Readers compare only results under compatible conditions.

**Evidence.** Research leads, not a verified reader outcome: [MLPerf Training divisions](https://mlcommons.org/benchmarks/training/#divisions) · [MLPerf Endpoints divisions and scenarios](https://docs.mlcommons.org/endpoints-submission-docs/understand/divisions-and-scenarios/)
