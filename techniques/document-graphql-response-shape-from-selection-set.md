<!-- catalog
{
  "title": "Document GraphQL response shape from selection set",
  "summary": "Match the example response to its exact selected fields and nesting.",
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
  "use_when": "Clients choose response fields in a GraphQL query."
}
-->

# Document GraphQL response shape from selection set

**Use when.** Clients choose response fields in a GraphQL query.

**Problem.** A sample response includes fields not requested by the example.

**Practice.** Match the example response to its exact selected fields and nesting.

**Example (illustrative).** A query requesting name and id shows only those requested fields.

**Limits.** Use the actual schema and a disposable endpoint. Match selection shape, variable types, aliases and fragment applicability; sample fields do not imply access to every schema field. The example is illustrative, not an executed result.

**Result to check.** Execute the query and compare returned keys with the example.

**Evidence.** [Primary research lead](https://graphql.org/learn/queries/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
