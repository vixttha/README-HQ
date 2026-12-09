<!-- catalog
{
  "title": "Document model library integration metadata",
  "summary": "State the supported library and loading method alongside a matching example; distinguish metadata discovery from execution evidence.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A model host uses library metadata for loading routes."
}
-->

# Document model library integration metadata

**Use when.** A model host uses library metadata for loading routes.

**Problem.** A model host uses library metadata for loading routes. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State the supported library and loading method alongside a matching example; distinguish metadata discovery from execution evidence.

**Example (illustrative).** A card identifies the actual loader used by its minimal inference example.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Check card metadata against the supported example and execute only in an authorized environment.

**Evidence.** Primary guidance: [model documentation](https://huggingface.co/docs/hub/en/model-cards). This is a proposed README adaptation, not an independently observed reader outcome.
