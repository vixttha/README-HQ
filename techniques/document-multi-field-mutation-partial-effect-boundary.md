<!-- catalog
{
  "title": "Document multi-field mutation partial-effect boundary",
  "summary": "State whether the implementation provides additional atomicity and document recovery if an earlier effect remains.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "graphql-mutations",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A GraphQL operation contains multiple mutation fields."
}
-->

# Document multi-field mutation partial-effect boundary

**Use when.** A GraphQL operation contains multiple mutation fields.

**Problem.** Readers assume the entire operation is one atomic transaction.

**Practice.** State whether the implementation provides additional atomicity and document recovery if an earlier effect remains.

**Example (illustrative).** One disposable mutation succeeds before a later mutation returns an error.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run a two-field fixture and inspect final persisted state.

**Evidence.** [Primary research lead](https://graphql.org/learn/mutations/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
