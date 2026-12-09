<!-- catalog
{
  "title": "Explain polygon exterior and interior ring roles",
  "summary": "Describe ring ordering and closure expectations.",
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
  "use_when": "A GeoJSON polygon contains multiple rings."
}
-->

# Explain polygon exterior and interior ring roles

**Use when.** A GeoJSON polygon contains multiple rings.

**Problem.** Readers interpret holes as independent exterior shapes.

**Practice.** Describe ring ordering and closure expectations.

**Example (illustrative).** A sample area contains one interior hole.

**Limits.** Use RFC 7946 semantics and the actual geometry type. Coordinate order, ring structure, bounding boxes and antimeridian handling require representative fixtures; visual preview alone is insufficient. The example is illustrative, not an executed result.

**Result to check.** Use a synthetic polygon with an exterior and a hole. Inspect closure, ring roles and winding; document whether legacy winding is accepted.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Section 3.1.6](https://www.rfc-editor.org/rfc/rfc7946.txt). The RFC defines ring closure, exterior/interior ordering and winding; parsers should not reject solely for legacy winding. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
