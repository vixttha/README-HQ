<!-- catalog
{
  "title": "Label presigned URLs as sensitive capabilities",
  "summary": "Use redacted examples and describe secure distribution.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "s3-signed-access",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A signed link grants temporary object access."
}
-->

# Label presigned URLs as sensitive capabilities

**Use when.** A signed link grants temporary object access.

**Problem.** Readers paste active URLs into public logs.

**Practice.** Use redacted examples and describe secure distribution.

**Example (illustrative).** Replace signature parameters with placeholders.

**Limits.** Use an isolated bucket and synthetic objects. A presigned URL is a capability; redact it and never publish live credentials. Its actual validity depends on signing credentials, policy and operation. The example is illustrative, not an executed result.

**Result to check.** Check published docs for live signatures.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
