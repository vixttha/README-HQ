<!-- catalog
{
  "title": "Distinguish GeoJSON feature from geometry object",
  "summary": "Show the required top-level object and nested geometry.",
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
  "use_when": "A spatial API accepts multiple object types."
}
-->

# Distinguish GeoJSON feature from geometry object

**Use when.** A spatial API accepts multiple object types.

**Problem.** Readers send bare coordinates where feature metadata is expected.

**Practice.** Show the required top-level object and nested geometry.

**Example (illustrative).** A feature carries geometry and properties.

**Limits.** Use RFC 7946 semantics and the actual geometry type. Coordinate order, ring structure, bounding boxes and antimeridian handling require representative fixtures; visual preview alone is insufficient. The example is illustrative, not an executed result.

**Result to check.** Validate both accepted and rejected fixture shapes.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
