<!-- catalog
{
  "title": "Break down evaluation results by meaningful groups",
  "summary": "Report consistent metrics and sample coverage for relevant slices without asserting untested groups.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Aggregate model results hide relevant variation across groups."
}
-->

# Break down evaluation results by meaningful groups

**Use when.** Aggregate model results hide relevant variation across groups.

**Problem.** Aggregate model results hide relevant variation across groups. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Report consistent metrics and sample coverage for relevant slices without asserting untested groups.

**Example (illustrative).** Illustrative: separate language scores with per-language sample counts.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can identify measured slices and their coverage limits.

**Evidence.** Research leads, not a verified reader outcome: [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) · [Google evaluation guidance](https://developers.google.com/machine-learning/crash-course/fairness/evaluating-for-bias)
