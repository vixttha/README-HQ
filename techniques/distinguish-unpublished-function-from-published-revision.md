<!-- catalog
{
  "title": "Distinguish unpublished function from published revision",
  "summary": "State whether each example uses a published version or mutable target.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-versions",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A serverless deployment has immutable versions."
}
-->

# Distinguish unpublished function from published revision

**Use when.** A serverless deployment has immutable versions.

**Problem.** Consumers reference mutable development code unexpectedly.

**Practice.** State whether each example uses a published version or mutable target.

**Example (illustrative).** Production integration references a numbered version.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the qualified function identifier.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
