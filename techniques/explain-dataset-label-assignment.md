<!-- catalog
{
  "title": "Explain how dataset labels were assigned",
  "summary": "Document label definitions, annotation instructions and disagreement resolution.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "datasets"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Dataset labels depend on annotation decisions."
}
-->

# Explain how dataset labels were assigned

**Use when.** Dataset labels depend on annotation decisions.

**Problem.** Dataset labels depend on annotation decisions. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Document label definitions, annotation instructions and disagreement resolution.

**Example (illustrative).** Illustrative: two annotators label each span; unresolved disagreement is adjudicated.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can interpret labels and locate the annotation rules.

**Evidence.** Research leads, not a verified reader outcome: [RefRESD dataset README](https://huggingface.co/datasets/eleftheria/refresd/blob/33c084dafbec95b939fdd16be527d74fcefdc406/README.md) · [Hugging Face dataset card template](https://huggingface.co/datasets/templates/dataset-card-example/blob/main/README.md?code=true)
