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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the geometry in a compatible viewer.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
