<!-- catalog
{
  "title": "Separate firmware version from hardware compatibility",
  "summary": "List supported board and partition configurations alongside firmware version.",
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
  "use_when": "A binary targets specific embedded configurations."
}
-->

# Separate firmware version from hardware compatibility

**Use when.** A binary targets specific embedded configurations.

**Problem.** Readers select an image solely by version number.

**Practice.** List supported board and partition configurations alongside firmware version.

**Example (illustrative).** The test image targets one board revision.

**Limits.** Use the actual board, partition table and firmware configuration. Check rollback capability and interruption behavior in simulation or on designated equipment; never flash an unrelated live device. The example is illustrative, not an executed result.

**Result to check.** Compare artifact metadata with supported configuration.

**Evidence.** [Primary research lead](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [Match firmware to the physical hardware revision](match-firmware-to-the-physical-hardware-revision.md). This specialization adds OTA partition and compatibility constraints; use the generic board-revision mapping when no OTA-specific boundary exists.
