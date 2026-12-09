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

**Limits.** Use the dataset's declared coordinate reference system, extent and appropriate transformation operation. Do not relabel coordinates as a substitute for reprojection, or infer distance accuracy from visual alignment. The example is illustrative, not an executed result.

**Result to check.** Inspect layer metadata and project settings.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
