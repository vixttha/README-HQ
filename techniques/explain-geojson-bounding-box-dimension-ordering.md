<!-- catalog
{
  "title": "Explain GeoJSON bounding box dimension ordering",
  "summary": "Show the coordinate-axis sequence and dimension count.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "geojson-contract",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Spatial metadata includes a bounding box."
}
-->

# Explain GeoJSON bounding box dimension ordering

**Use when.** Spatial metadata includes a bounding box.

**Problem.** Readers interpret minima and maxima in the wrong axis order.

**Practice.** Show the coordinate-axis sequence and dimension count.

**Example (illustrative).** A two-dimensional box lists its lower and upper corners.

**Limits.** Use RFC 7946 semantics and the actual geometry type. Coordinate order, ring structure, bounding boxes and antimeridian handling require representative fixtures; visual preview alone is insufficient. The example is illustrative, not an executed result.

**Result to check.** Compare the bounding box against fixture coordinates.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
