<!-- catalog
{
  "title": "Explain localized plural or grammatical variation",
  "summary": "Describe supported message variants and avoid constructing translations by concatenating fixed word fragments.",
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
  "use_when": "A project produces dynamic translated messages."
}
-->

# Explain localized plural or grammatical variation

**Use when.** A project produces dynamic translated messages.

**Problem.** A project produces dynamic translated messages. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe supported message variants and avoid constructing translations by concatenating fixed word fragments.

**Example (illustrative).** A message uses the locale's supported count-sensitive form.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect representative count values in a supported translated fixture.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
