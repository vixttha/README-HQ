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

**Result to check.** Open the source and inspect the export inventory.

**Evidence.** [Primary research lead](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
