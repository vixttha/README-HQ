<!-- catalog
{
  "title": "Document model license metadata alignment",
  "summary": "Ensure the card license identifier or link describes the actual applicable model terms; identify separate code and dataset rights where relevant.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A model host displays license metadata separately from license files."
}
-->

# Document model license metadata alignment

**Use when.** A model host displays license metadata separately from license files.

**Problem.** A model host displays license metadata separately from license files. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Ensure the card license identifier or link describes the actual applicable model terms; identify separate code and dataset rights where relevant.

**Example (illustrative).** The weight license field links to its terms rather than implying the training data shares them.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare the card metadata with the exact distributed material and notices.

**Evidence.** Primary guidance: [cards documentation](https://huggingface.co/docs/huggingface_hub/package_reference/cards). This is a proposed README adaptation, not an independently observed reader outcome.
