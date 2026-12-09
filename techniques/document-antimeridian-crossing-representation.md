<!-- catalog
{
  "title": "Document antimeridian crossing representation",
  "summary": "Describe supported splitting and representation conventions.",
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
  "use_when": "A geometry crosses the longitude discontinuity."
}
-->

# Document antimeridian crossing representation

**Use when.** A geometry crosses the longitude discontinuity.

**Problem.** Consumers draw an unintended line across the map.

**Practice.** Describe supported splitting and representation conventions.

**Example (illustrative).** A crossing fixture uses appropriately divided geometry.

**Limits.** Use RFC 7946 semantics and the actual geometry type. Coordinate order, ring structure, bounding boxes and antimeridian handling require representative fixtures; visual preview alone is insufficient. The example is illustrative, not an executed result.

**Result to check.** Compare a synthetic crossing geometry with its split equivalent in the supported consumer; verify the intended short crossing rather than an unintended world-spanning line.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Section 3.1.9](https://www.rfc-editor.org/rfc/rfc7946.txt). The RFC recommends cutting crossing geometries for interoperability; it is not a universal parser rejection rule. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
