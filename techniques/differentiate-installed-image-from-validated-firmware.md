<!-- catalog
{
  "title": "Differentiate installed image from validated firmware",
  "summary": "Describe the validation milestone before declaring the update successful.",
  "tasks": [
    "handoff",
    "quickstart"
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
  "use_when": "A new image can boot pending confirmation."
}
-->

# Differentiate installed image from validated firmware

**Use when.** A new image can boot pending confirmation.

**Problem.** Operators announce success too early.

**Practice.** Describe the validation milestone before declaring the update successful.

**Example (illustrative).** A device self-test confirms the candidate image.

**Limits.** Use the actual board, partition table and firmware configuration. Check rollback capability and interruption behavior in simulation or on designated equipment; never flash an unrelated live device. The example is illustrative, not an executed result.

**Result to check.** Use a simulator or designated test device to observe the state.

**Evidence.** [Primary research lead](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
