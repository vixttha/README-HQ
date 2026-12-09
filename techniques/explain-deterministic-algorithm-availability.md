<!-- catalog
{
  "title": "Explain deterministic algorithm availability",
  "summary": "State the actual configuration and what happens when an operation lacks a supported deterministic implementation.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ml-reproducibility",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A framework can select deterministic implementations for some operations."
}
-->

# Explain deterministic algorithm availability

**Use when.** A framework can select deterministic implementations for some operations.

**Problem.** A framework can select deterministic implementations for some operations. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual configuration and what happens when an operation lacks a supported deterministic implementation.

**Example (illustrative).** A fixture requests deterministic behavior and reports an unsupported operation if encountered.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect effective settings and run the named fixture operations.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
