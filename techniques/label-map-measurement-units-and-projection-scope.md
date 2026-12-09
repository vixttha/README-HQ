<!-- catalog
{
  "title": "Label map measurement units and projection scope",
  "summary": "State measurement units, CRS and appropriate extent.",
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
  "use_when": "A map is used for distance or area measurements."
}
-->

# Label map measurement units and projection scope

**Use when.** A map is used for distance or area measurements.

**Problem.** Readers interpret degrees as linear distances.

**Practice.** State measurement units, CRS and appropriate extent.

**Example (illustrative).** A local projected map reports meters.

**Limits.** Use the dataset's declared coordinate reference system, extent and appropriate transformation operation. Do not relabel coordinates as a substitute for reprojection, or infer distance accuracy from visual alignment. The example is illustrative, not an executed result.

**Result to check.** Compare a known reference distance in the sample.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
