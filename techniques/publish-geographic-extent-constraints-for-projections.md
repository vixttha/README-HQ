<!-- catalog
{
  "title": "Publish geographic extent constraints for projections",
  "summary": "Document intended geographic coverage and limitations.",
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
  "use_when": "A coordinate system is suitable only within an area."
}
-->

# Publish geographic extent constraints for projections

**Use when.** A coordinate system is suitable only within an area.

**Problem.** Readers extrapolate a local workflow globally.

**Practice.** Document intended geographic coverage and limitations.

**Example (illustrative).** A regional map uses its appropriate projected zone.

**Limits.** Use the dataset's declared coordinate reference system, extent and appropriate transformation operation. Do not relabel coordinates as a substitute for reprojection, or infer distance accuracy from visual alignment. The example is illustrative, not an executed result.

**Result to check.** Inspect sample extent against CRS area of use.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
