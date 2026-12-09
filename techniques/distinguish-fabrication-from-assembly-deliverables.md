<!-- catalog
{
  "title": "Distinguish fabrication from assembly deliverables",
  "summary": "List fabrication and assembly artifacts as separate deliverables.",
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
  "use_when": "A board may be manufactured and assembled by separate services."
}
-->

# Distinguish fabrication from assembly deliverables

**Use when.** A board may be manufactured and assembled by separate services.

**Problem.** Readers send the wrong package to a supplier.

**Practice.** List fabrication and assembly artifacts as separate deliverables.

**Example (illustrative).** Gerbers serve fabrication while placement data serves assembly.

**Limits.** Use the actual board revision, KiCad release and fabricator requirements. Inspect generated outputs and design rules; a render or sample stackup is not manufacturing approval. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual board revision and supplier requirements; generate authorized disposable outputs and inventory the fabrication layer and drill files, component placement files and applicable parts list. Check coordinates, side, units and revision against the intended supplier route.

**Evidence.** [KiCad 9.0 PCB editor](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Gerber and component placement exports have distinct purposes; some combined formats can contain both categories. Edition-specific reference; target execution and README adoption remain unverified.

**Related technique.** [link a parts list for the hardware revision](link-a-parts-list-for-the-hardware-revision.md). A bill of materials identifies parts and quantities; this fabrication/assembly record distinguishes manufacturing geometry and drill information from placement and assembly deliverables.
