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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Plot the fixture and confirm its intended location.

**Evidence.** [Primary research lead](https://www.rfc-editor.org/rfc/rfc7946). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
