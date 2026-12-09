<!-- catalog
{
  "title": "Distinguish root and child module configuration",
  "summary": "Show where callers supply provider configuration and where module requirements live.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A reusable module is configured by a caller."
}
-->

# Distinguish root and child module configuration

**Use when.** A reusable module is configured by a caller.

**Problem.** A reusable module is configured by a caller. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Show where callers supply provider configuration and where module requirements live.

**Example (illustrative).** A child module receives a configured provider from the root rather than asking readers to edit its internals.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** A minimal caller initializes the module without changing its source.

**Evidence.** Primary guidance: [tf documentation](https://developer.hashicorp.com/terraform/language/providers/requirements). This is a proposed README adaptation, not an independently observed reader outcome.
