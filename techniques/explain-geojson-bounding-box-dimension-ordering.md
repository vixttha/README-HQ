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

**Result to check.** Validate a two-dimensional four-value box and a three-dimensional six-value box; include a crossing fixture where the eastern longitude is numerically smaller.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Sections 5 and 5.2](https://www.rfc-editor.org/rfc/rfc7946.txt). Bounding boxes have twice the dimension count; antimeridian-spanning longitude bounds require special interpretation. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
