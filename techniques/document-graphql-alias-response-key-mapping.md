<!-- catalog
{
  "title": "Document GraphQL alias response key mapping",
  "summary": "Show aliases and identify the matching response keys.",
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
  "use_when": "A query requests the same field with different arguments."
}
-->

# Document GraphQL alias response key mapping

**Use when.** A query requests the same field with different arguments.

**Problem.** The response cannot otherwise distinguish the two selected results.

**Practice.** Show aliases and identify the matching response keys.

**Example (illustrative).** A query labels two sample projects first and second.

**Limits.** Use the actual schema and a disposable endpoint. Match selection shape, variable types, aliases and fragment applicability; sample fields do not imply access to every schema field. The example is illustrative, not an executed result.

**Result to check.** Execute the query and inspect both aliased keys.

**Evidence.** [Primary research lead](https://graphql.org/learn/queries/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
