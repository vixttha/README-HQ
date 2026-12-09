<!-- catalog
{
  "title": "Document drill file origin consistency",
  "summary": "State the coordinate origin convention for the exported package.",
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
  "use_when": "Board fabrication exports share coordinate assumptions."
}
-->

# Document drill file origin consistency

**Use when.** Board fabrication exports share coordinate assumptions.

**Problem.** Drill and copper data can be misaligned.

**Practice.** State the coordinate origin convention for the exported package.

**Example (illustrative).** Drill and plot exports use the same reference origin.

**Limits.** Use the actual board revision, KiCad release and fabricator requirements. Inspect generated outputs and design rules; a render or sample stackup is not manufacturing approval. The example is illustrative, not an executed result.

**Result to check.** Overlay outputs in a viewer and inspect alignment.

**Evidence.** [Primary research lead](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
