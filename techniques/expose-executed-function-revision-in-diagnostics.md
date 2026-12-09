<!-- catalog
{
  "title": "Expose executed function revision in diagnostics",
  "summary": "Explain how to capture the executed version in logs or metadata.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A request can reach multiple deployed versions."
}
-->

# Expose executed function revision in diagnostics

**Use when.** A request can reach multiple deployed versions.

**Problem.** Bug reports cannot identify the running code.

**Practice.** Explain how to capture the executed version in logs or metadata.

**Example (illustrative).** Record the version alongside a correlation ID.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Find the version for a test invocation.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
