<!-- catalog
{
  "title": "Separate stateful and replaceable resource lifecycles",
  "summary": "Explain which components can be replaced independently and where destructive replacement has persistent consequences.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A deployment contains durable data and disposable compute."
}
-->

# Separate stateful and replaceable resource lifecycles

**Use when.** A deployment contains durable data and disposable compute.

**Problem.** A deployment contains durable data and disposable compute. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain which components can be replaced independently and where destructive replacement has persistent consequences.

**Example (illustrative).** A database module has a different maintenance route than stateless workers.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Inspect a nonproduction plan for unexpected replacement of persistent components.

**Evidence.** Primary guidance: [tfp documentation](https://developer.hashicorp.com/terraform/tutorials/modules/pattern-module-creation). This is a proposed README adaptation, not an independently observed reader outcome.
