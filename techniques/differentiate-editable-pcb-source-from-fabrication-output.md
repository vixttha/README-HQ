<!-- catalog
{
  "title": "Differentiate editable PCB source from fabrication output",
  "summary": "Label editable design files and generated manufacturing files separately.",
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
  "use_when": "A hardware repository ships board files and exports."
}
-->

# Differentiate editable PCB source from fabrication output

**Use when.** A hardware repository ships board files and exports.

**Problem.** Manufacturers receive editable source instead of production artifacts.

**Practice.** Label editable design files and generated manufacturing files separately.

**Example (illustrative).** The PCB source generates a fabrication archive.

**Limits.** Use the actual board revision, KiCad release and fabricator requirements. Inspect generated outputs and design rules; a render or sample stackup is not manufacturing approval. The example is illustrative, not an executed result.

**Result to check.** Open the actual board source in the stated KiCad edition, record its revision and selected fabrication settings, generate representative outputs only in a disposable copy, and compare the archive inventory and layer/drill coverage with the documented fabricator requirements.

**Evidence.** [KiCad 9.0 — generating outputs](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#generating_outputs). The board editor produces different manufacturing and interchange formats from the editable design. Edition-specific reference, not a commit pin; target execution and README adoption remain unverified.

**Related technique.** [route readers to editable designs and manufacturing exports](route-readers-to-editable-designs-and-manufacturing-exports.md). The general route separates audience destinations; this specialization requires board-revision-specific layer, drill and fabrication output inspection.
