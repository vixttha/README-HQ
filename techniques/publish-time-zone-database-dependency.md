<!-- catalog
{
  "title": "Publish time zone database dependency",
  "summary": "Identify the supported zone database source or fallback dependency.",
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
  "use_when": "An application resolves regional time rules."
}
-->

# Publish time zone database dependency

**Use when.** An application resolves regional time rules.

**Problem.** A platform lacks system zone information.

**Practice.** Identify the supported zone database source or fallback dependency.

**Example (illustrative).** A Windows environment installs the designated tzdata package.

**Limits.** Use the intended IANA database and version where known. Local civil time can be ambiguous or nonexistent; validate conversions with relevant dates and do not substitute a fixed offset for regional rules. The example is illustrative, not an executed result.

**Result to check.** Resolve a supported zone in a clean environment.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/zoneinfo.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
