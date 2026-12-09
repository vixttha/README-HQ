<!-- catalog
{
  "title": "Document mutation return selection as confirmation",
  "summary": "Select a stable identifier and the relevant changed value in the mutation response.",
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
  "use_when": "A mutation creates or changes a resource."
}
-->

# Document mutation return selection as confirmation

**Use when.** A mutation creates or changes a resource.

**Problem.** A reader assumes submitting the request proves the intended state exists.

**Practice.** Select a stable identifier and the relevant changed value in the mutation response.

**Example (illustrative).** A test rename selects the updated name and ID.

**Limits.** Use disposable objects and inspect the actual server's transaction guarantees. Serial mutation execution does not imply all-or-nothing rollback or that a submitted request achieved the intended state. The example is illustrative, not an executed result.

**Result to check.** Run the mutation against a disposable object and read it back.

**Evidence.** [Primary research lead](https://graphql.org/learn/mutations/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
