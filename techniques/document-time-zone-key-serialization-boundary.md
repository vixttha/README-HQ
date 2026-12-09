<!-- catalog
{
  "title": "Document time zone key serialization boundary",
  "summary": "Explain whether the representation stores a key rather than frozen rules.",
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
  "use_when": "A serialized zone reference is resolved when reopened."
}
-->

# Document time zone key serialization boundary

**Use when.** A serialized zone reference is resolved when reopened.

**Problem.** Readers assume all historical rule data is embedded.

**Practice.** Explain whether the representation stores a key rather than frozen rules.

**Example (illustrative).** A stored regional zone key resolves against available zone data.

**Limits.** Use the intended IANA database and version where known. Local civil time can be ambiguous or nonexistent; validate conversions with relevant dates and do not substitute a fixed offset for regional rules. The example is illustrative, not an executed result.

**Result to check.** Inspect serialization and reopen under the recorded environment.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/zoneinfo.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
