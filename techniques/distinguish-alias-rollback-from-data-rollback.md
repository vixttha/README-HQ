<!-- catalog
{
  "title": "Distinguish alias rollback from data rollback",
  "summary": "Describe code routing rollback separately from data recovery.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-alias",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A deployment can repoint an alias."
}
-->

# Distinguish alias rollback from data rollback

**Use when.** A deployment can repoint an alias.

**Problem.** Readers assume external state changes are reversed too.

**Practice.** Describe code routing rollback separately from data recovery.

**Example (illustrative).** Restore the previous function alias without implying database reversal.

**Limits.** Use a nonproduction function and qualified version or alias. Weighted routing is not a per-request guarantee, and changing routing does not undo side effects or migrate stored data. The example is illustrative, not an executed result.

**Result to check.** Confirm alias target and evaluate external effects.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
