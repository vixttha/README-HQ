<!-- catalog
{
  "title": "Explain trace span relationship semantics",
  "summary": "Describe what the actual relationship represents and distinguish asynchronous linkage from a strictly nested call.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "telemetry",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A trace depicts operations related by parentage or links."
}
-->

# Explain trace span relationship semantics

**Use when.** A trace depicts operations related by parentage or links.

**Problem.** A trace depicts operations related by parentage or links. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe what the actual relationship represents and distinguish asynchronous linkage from a strictly nested call.

**Example (illustrative).** A background job links to its initiating operation rather than remaining a synchronous child.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the emitted fixture span relationships.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
