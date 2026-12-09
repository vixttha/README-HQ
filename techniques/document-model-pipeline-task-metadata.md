<!-- catalog
{
  "title": "Document model pipeline task metadata",
  "summary": "Use the correct task identifier and connect it to the actual first inference example.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A model host discovers supported tasks through card metadata."
}
-->

# Document model pipeline task metadata

**Use when.** A model host discovers supported tasks through card metadata.

**Problem.** A model host discovers supported tasks through card metadata. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Use the correct task identifier and connect it to the actual first inference example.

**Example (illustrative).** A text classification card has task metadata matching the classification example.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare the rendered task label, card metadata and example capability.

**Evidence.** Primary guidance: [model documentation](https://huggingface.co/docs/hub/en/model-cards). This is a proposed README adaptation, not an independently observed reader outcome.
