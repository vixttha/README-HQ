<!-- catalog
{
  "title": "Map fabrication layers to board functions",
  "summary": "List exported layers and their purpose.",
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
  "use_when": "A fabrication package contains multiple layer files."
}
-->

# Map fabrication layers to board functions

**Use when.** A fabrication package contains multiple layer files.

**Problem.** Readers cannot tell which output represents copper or masks.

**Practice.** List exported layers and their purpose.

**Example (illustrative).** Identify top copper, solder mask and outline files.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the generated layers in a viewer.

**Evidence.** [Primary research lead](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
