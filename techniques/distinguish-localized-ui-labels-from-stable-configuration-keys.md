<!-- catalog
{
  "title": "Distinguish localized UI labels from stable configuration keys",
  "summary": "Name the stable machine-facing key separately from its actual localized label.",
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
  "use_when": "A reader changes settings through translated controls."
}
-->

# Distinguish localized UI labels from stable configuration keys

**Use when.** A reader changes settings through translated controls.

**Problem.** A reader changes settings through translated controls. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the stable machine-facing key separately from its actual localized label.

**Example (illustrative).** A translated display name maps to one unchanged configuration identifier.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the configuration before and after selecting the localized control.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
