<!-- catalog
{
  "title": "Explain firmware update slot layout",
  "summary": "Describe the supported partition layout and image roles.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "esp-ota",
    "research-expansion",
    "expansion-v017",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An embedded system supports over-the-air updates."
}
-->

# Explain firmware update slot layout

**Use when.** An embedded system supports over-the-air updates.

**Problem.** Readers cannot interpret active and alternate images.

**Practice.** Describe the supported partition layout and image roles.

**Example (illustrative).** The example device has two application slots.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare the documented layout with its partition file.

**Evidence.** [Primary research lead](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
