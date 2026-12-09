<!-- catalog
{
  "title": "Separate GraphQL operation document from variable payload",
  "summary": "Show a named operation and its variables as separate copyable blocks.",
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
  "use_when": "A GraphQL request accepts user-supplied values."
}
-->

# Separate GraphQL operation document from variable payload

**Use when.** A GraphQL request accepts user-supplied values.

**Problem.** Readers interpolate values into a reusable operation string.

**Practice.** Show a named operation and its variables as separate copyable blocks.

**Example (illustrative).** A query declares a project ID variable and supplies it in a JSON variables object.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the same operation with two synthetic IDs.

**Evidence.** [Primary research lead](https://graphql.org/learn/queries/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
