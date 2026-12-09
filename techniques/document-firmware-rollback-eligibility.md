<!-- catalog
{
  "title": "Document firmware rollback eligibility",
  "summary": "State rollback prerequisites and supported limitations.",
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
  "use_when": "A device may restore a prior valid application."
}
-->

# Document firmware rollback eligibility

**Use when.** A device may restore a prior valid application.

**Problem.** Readers assume every failure is reversible.

**Practice.** State rollback prerequisites and supported limitations.

**Example (illustrative).** A rollback-capable fixture retains a valid prior image.

**Limits.** Use the actual board, partition table and firmware configuration. Check rollback capability and interruption behavior in simulation or on designated equipment; never flash an unrelated live device. The example is illustrative, not an executed result.

**Result to check.** Review configuration and approved test evidence.

**Evidence.** [Primary research lead](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
