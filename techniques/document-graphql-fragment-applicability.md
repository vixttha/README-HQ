<!-- catalog
{
  "title": "Document GraphQL fragment applicability",
  "summary": "Name the fragment type condition and include a matching and nonmatching fixture.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "graphql-operations",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A query reuses a fragment across selections or concrete types."
}
-->

# Document GraphQL fragment applicability

**Use when.** A query reuses a fragment across selections or concrete types.

**Problem.** Readers expect fragment fields on objects outside the applicable type.

**Practice.** Name the fragment type condition and include a matching and nonmatching fixture.

**Example (illustrative).** An item fragment contributes fields only for its supported concrete type.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the query over fixtures of both types.

**Evidence.** [Primary research lead](https://graphql.org/learn/queries/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
