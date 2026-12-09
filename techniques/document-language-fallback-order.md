<!-- catalog
{
  "title": "Document language fallback order",
  "summary": "Explain the actual fallback selection and how readers recognize untranslated content.",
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
  "use_when": "A requested translation may not exist."
}
-->

# Document language fallback order

**Use when.** A requested translation may not exist.

**Problem.** A requested translation may not exist. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the actual fallback selection and how readers recognize untranslated content.

**Example (illustrative).** A missing regional translation falls back to its supported base language when configured.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Request a supported and unsupported locale and inspect the selected content.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
