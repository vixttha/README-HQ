<!-- catalog
{
  "title": "Explain infrastructure state exposure",
  "summary": "Explain that display masking is not proof of encrypted or secret-free state; describe the supported storage and access route.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An infrastructure tool persists sensitive state."
}
-->

# Explain infrastructure state exposure

**Use when.** An infrastructure tool persists sensitive state.

**Problem.** An infrastructure tool persists sensitive state. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain that display masking is not proof of encrypted or secret-free state; describe the supported storage and access route.

**Example (illustrative).** A masked value in plan output may still exist in stored state; use an authorized backend.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Check the declared backend and access controls using synthetic values only.

**Evidence.** Primary guidance: [tfr documentation](https://developer.hashicorp.com/terraform/language/expressions/references). This is a proposed README adaptation, not an independently observed reader outcome.
