<!-- catalog
{
  "title": "Document GeoJSON coordinate axis order",
  "summary": "State the prescribed axis order and use a recognizable sample point.",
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
  "use_when": "A project consumes GeoJSON positions."
}
-->

# Document GeoJSON coordinate axis order

**Use when.** A project consumes GeoJSON positions.

**Problem.** Readers swap latitude and longitude.

**Practice.** State the prescribed axis order and use a recognizable sample point.

**Example (illustrative).** A sample position lists longitude before latitude.

**Limits.** Use RFC 7946 semantics and the actual geometry type. Coordinate order, ring structure, bounding boxes and antimeridian handling require representative fixtures; visual preview alone is insufficient. The example is illustrative, not an executed result.

**Result to check.** Plot the fixture and confirm its intended location.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
