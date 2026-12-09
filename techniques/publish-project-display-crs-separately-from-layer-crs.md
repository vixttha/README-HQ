<!-- catalog
{
  "title": "Publish project display CRS separately from layer CRS",
  "summary": "Document project and source layer coordinate systems.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "qgis-projections",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A GIS project combines layers with different projections."
}
-->

# Publish project display CRS separately from layer CRS

**Use when.** A GIS project combines layers with different projections.

**Problem.** Readers assume the display setting changes stored data.

**Practice.** Document project and source layer coordinate systems.

**Example (illustrative).** The map displays a projected CRS while a source remains geographic.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect layer metadata and project settings.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
