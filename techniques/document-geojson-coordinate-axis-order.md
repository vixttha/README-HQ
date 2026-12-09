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

**Result to check.** Parse a fictional point with clearly different longitude and latitude values; assert their exact decoded values and reject a swapped or out-of-range latitude where the consumer validates it.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Sections 3.1.1 and 4](https://www.rfc-editor.org/rfc/rfc7946.txt). RFC 7946 geographic positions use longitude then latitude in degrees; altitude is optional. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
