<!-- catalog
{
  "title": "Describe alias traffic weight semantics",
  "summary": "Explain probabilistic routing and observation limits.",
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
  "use_when": "Function aliases split traffic between versions."
}
-->

# Describe alias traffic weight semantics

**Use when.** Function aliases split traffic between versions.

**Problem.** A canary percentage is interpreted as a deterministic request sequence.

**Practice.** Explain probabilistic routing and observation limits.

**Example (illustrative).** A small traffic weight routes some invocations to the candidate.

**Limits.** Use a nonproduction function and qualified version or alias. Weighted routing is not a per-request guarantee, and changing routing does not undo side effects or migrate stored data. The example is illustrative, not an executed result.

**Result to check.** Inspect routing settings and observe a test sample.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
