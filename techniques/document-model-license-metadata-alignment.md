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

**Problem.** A displayed license label can imply reuse rights for weights, code or datasets that the actual accompanying terms do not grant.

**Practice.** Ensure the card license identifier or link describes the actual applicable model terms; identify separate code and dataset rights where relevant.

**Example (illustrative).** The weight license field links to its terms rather than implying the training data shares them.

**Limits.** A card field is not itself proof of ownership, license compatibility or a reuse grant. Preserve third-party and previous terms; identify unresolved rights and avoid downloading or redistributing restricted material.

**Result to check.** Inspect the exact model revision, card YAML license fields and linked license files; compare their scope against weights, code and data separately. Flag absent, inconsistent or unsupported metadata without inferring permission.

**Evidence.** [Hugging Face model cards](https://huggingface.co/docs/hub/main/en/model-cards) and [card metadata fields](https://huggingface.co/docs/huggingface_hub/package_reference/cards). The host displays license metadata and the card API provides license identifiers and links. Live references inspected; target execution and README adoption remain unverified.

**Related technique.** [license and reuse link](license-and-reuse-link.md). This specialization checks host-displayed model-card fields against the applicable terms for distributed weights; the general licensing link routes readers to actual terms for each kind of asset.
