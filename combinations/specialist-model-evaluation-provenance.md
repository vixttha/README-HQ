<!-- catalog
{
  "title": "Model evaluation provenance",
  "summary": "Interpret a model score in its actual evaluation context.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ai-ml",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "link-evaluation-results-to-dataset-identity",
    "disclose-training-evaluation-overlap-checks",
    "label-comparable-benchmark-results",
    "break-down-evaluation-by-meaningful-groups"
  ]
}
-->

# Model evaluation provenance

**Reader task.** Interpret a model score in its actual evaluation context.

**Use when.** A ai-ml project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Link evaluation results to dataset identity](../techniques/link-evaluation-results-to-dataset-identity.md) | Associate each score with the exact dataset and split used; explain the evaluation setup rather than assuming a shared benchmark label. |
| [Disclose checks for training and evaluation overlap](../techniques/disclose-training-evaluation-overlap-checks.md) | Describe sources checked, overlap method, match disposition and inaccessible sources. |
| [Label which benchmark results can be compared](../techniques/label-comparable-benchmark-results.md) | Group measurements by rule set, baseline, workload and quality target. |
| [Break down evaluation results by meaningful groups](../techniques/break-down-evaluation-by-meaningful-groups.md) | Report consistent metrics and sample coverage for relevant slices without asserting untested groups. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Interpret a model score in its actual evaluation context. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
