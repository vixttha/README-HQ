<!-- catalog
{
  "title": "Describe time zone search path configuration",
  "summary": "Document intended data search path when customized.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-zoneinfo",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A runtime permits alternate zone database locations."
}
-->

# Describe time zone search path configuration

**Use when.** A runtime permits alternate zone database locations.

**Problem.** Reproduction differs across custom data installations.

**Practice.** Document intended data search path when customized.

**Example (illustrative).** A test runtime uses its designated zone data directory.

**Limits.** Use the intended IANA database and version where known. Local civil time can be ambiguous or nonexistent; validate conversions with relevant dates and do not substitute a fixed offset for regional rules. The example is illustrative, not an executed result.

**Result to check.** Inspect the configured path and sample conversion.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/zoneinfo.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
