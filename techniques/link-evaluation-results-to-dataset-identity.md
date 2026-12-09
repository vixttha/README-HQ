<!-- catalog
{
  "title": "Link evaluation results to dataset identity",
  "summary": "Associate each score with the exact dataset and split used; explain the evaluation setup rather than assuming a shared benchmark label.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Model scores are reported for named evaluation datasets."
}
-->

# Link evaluation results to dataset identity

**Use when.** Model scores are reported for named evaluation datasets.

**Problem.** Model scores are reported for named evaluation datasets. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Associate each score with the exact dataset and split used; explain the evaluation setup rather than assuming a shared benchmark label.

**Example (illustrative).** A reported metric names the evaluation dataset revision and test partition.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Inspect the score's dataset reference and split against the available evaluation configuration.

**Evidence.** Primary guidance: [cards documentation](https://huggingface.co/docs/huggingface_hub/package_reference/cards). This is a proposed README adaptation, not an independently observed reader outcome.
