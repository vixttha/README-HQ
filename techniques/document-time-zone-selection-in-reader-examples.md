<!-- catalog
{
  "title": "Document time-zone selection in reader examples",
  "summary": "State the actual selected zone and distinguish it from the stored instant or server configuration.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "internationalization",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A displayed timestamp depends on a time-zone setting."
}
-->

# Document time-zone selection in reader examples

**Use when.** A displayed timestamp depends on a time-zone setting.

**Problem.** A displayed timestamp depends on a time-zone setting. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual selected zone and distinguish it from the stored instant or server configuration.

**Example (illustrative).** A fixture event is shown in the user's selected zone without changing its stored time.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the same fixture in two supported zones.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
