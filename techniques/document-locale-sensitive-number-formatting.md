<!-- catalog
{
  "title": "Document locale-sensitive number formatting",
  "summary": "Name the locale and distinguish displayed formatting from the machine-readable numeric representation.",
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
  "use_when": "An example contains numbers formatted differently by locale."
}
-->

# Document locale-sensitive number formatting

**Use when.** An example contains numbers formatted differently by locale.

**Problem.** An example contains numbers formatted differently by locale. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the locale and distinguish displayed formatting from the machine-readable numeric representation.

**Example (illustrative).** A localized value uses a regional decimal separator while exported JSON retains its numeric form.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare display and exported fixture values.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
