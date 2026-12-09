<!-- catalog
{
  "title": "Describe coordinate transformation operation choice",
  "summary": "Identify the selected operation and required grids where relevant.",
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
  "use_when": "Several transformations may exist between coordinate systems."
}
-->

# Describe coordinate transformation operation choice

**Use when.** Several transformations may exist between coordinate systems.

**Problem.** Reproducibility depends on an unstated operation.

**Practice.** Identify the selected operation and required grids where relevant.

**Example (illustrative).** The sample specifies its datum transformation.

**Limits.** Use the dataset's declared coordinate reference system, extent and appropriate transformation operation. Do not relabel coordinates as a substitute for reprojection, or infer distance accuracy from visual alignment. The example is illustrative, not an executed result.

**Result to check.** Repeat with the documented operation and compare control points.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
