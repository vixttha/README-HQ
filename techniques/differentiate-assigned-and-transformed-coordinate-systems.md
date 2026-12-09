<!-- catalog
{
  "title": "Differentiate assigned and transformed coordinate systems",
  "summary": "Explain assignment versus coordinate transformation and when each applies.",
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
  "use_when": "Spatial data may have missing or different CRS metadata."
}
-->

# Differentiate assigned and transformed coordinate systems

**Use when.** Spatial data may have missing or different CRS metadata.

**Problem.** Readers relabel coordinates instead of reprojecting them.

**Practice.** Explain assignment versus coordinate transformation and when each applies.

**Example (illustrative).** Assign a known source CRS before exporting to another CRS.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare sample coordinates and output CRS metadata.

**Evidence.** [Primary research lead](https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
