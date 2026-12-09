<!-- catalog
{
  "title": "Document locale-aware sorting behavior",
  "summary": "State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.",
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
  "use_when": "A list is sorted using language-sensitive rules."
}
-->

# Document locale-aware sorting behavior

**Use when.** A list is sorted using language-sensitive rules.

**Problem.** A list is sorted using language-sensitive rules. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.

**Example (illustrative).** A sample list is sorted according to the selected locale's configured behavior.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare a controlled multilingual fixture under the documented sorting settings.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
