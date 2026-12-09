<!-- catalog
{
  "title": "Publish board stackup as manufacturing metadata",
  "summary": "Record approved stackup and relevant manufacturing constraints.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kicad-fabrication",
    "research-expansion",
    "expansion-v017",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A multilayer design depends on stackup assumptions."
}
-->

# Publish board stackup as manufacturing metadata

**Use when.** A multilayer design depends on stackup assumptions.

**Problem.** Readers infer layer material and thickness from screenshots.

**Practice.** Record approved stackup and relevant manufacturing constraints.

**Example (illustrative).** The board metadata identifies dielectric and copper layers.

**Limits.** Use the actual board revision, KiCad release and fabricator requirements. Inspect generated outputs and design rules; a render or sample stackup is not manufacturing approval. The example is illustrative, not an executed result.

**Result to check.** Compare the documented stackup with the design settings.

**Evidence.** [Primary research lead](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
