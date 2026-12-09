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

**Result to check.** Compare the archive contents with supplier requirements.

**Evidence.** [Primary research lead](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
