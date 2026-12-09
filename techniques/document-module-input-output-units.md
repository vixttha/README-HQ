<!-- catalog
{
  "title": "Document module input and output units",
  "summary": "Link generated variable and output references; give units, semantics and sensitive-value handling for nonobvious fields.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A module exposes typed inputs and outputs with operational meaning."
}
-->

# Document module input and output units

**Use when.** A module exposes typed inputs and outputs with operational meaning.

**Problem.** A module exposes typed inputs and outputs with operational meaning. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Link generated variable and output references; give units, semantics and sensitive-value handling for nonobvious fields.

**Example (illustrative).** A capacity input is measured in GiB; an output is a resource ID rather than a URL.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare examples with actual variable and output declarations.

**Evidence.** Primary guidance: [tfs documentation](https://developer.hashicorp.com/terraform/language/modules/develop/structure). This is a proposed README adaptation, not an independently observed reader outcome.
