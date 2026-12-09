<!-- catalog
{
  "title": "Document IANA time zone identifier instead of fixed offset",
  "summary": "Use the supported regional zone identifier and explain its purpose.",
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
  "use_when": "A scheduling system follows regional clock changes."
}
-->

# Document IANA time zone identifier instead of fixed offset

**Use when.** A scheduling system follows regional clock changes.

**Problem.** A fixed offset gives incorrect dates in another season.

**Practice.** Use the supported regional zone identifier and explain its purpose.

**Example (illustrative).** A schedule uses America/Detroit rather than a permanent offset.

**Limits.** Use the intended IANA database and version where known. Local civil time can be ambiguous or nonexistent; validate conversions with relevant dates and do not substitute a fixed offset for regional rules. The example is illustrative, not an executed result.

**Result to check.** Check winter and summer offsets.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/zoneinfo.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
