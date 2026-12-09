<!-- catalog
{
  "title": "Explain how dataset splits were made",
  "summary": "Name partition purpose, size, selection rule and grouping unit that cannot cross splits.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "datasets"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A dataset provides partitions for different tasks."
}
-->

# Explain how dataset splits were made

**Use when.** A dataset provides partitions for different tasks.

**Problem.** A dataset provides partitions for different tasks. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Name partition purpose, size, selection rule and grouping unit that cannot cross splits.

**Example (illustrative).** Illustrative: all recordings from one speaker remain in one split.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can select the correct partition and inspect the grouping rule.

**Evidence.** Research leads, not a verified reader outcome: [Samrómur speech dataset README](https://huggingface.co/datasets/language-and-voice-lab/samromur_asr) · [scikit-learn grouped splits](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html)
