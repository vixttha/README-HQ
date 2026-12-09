<!-- catalog
{
  "title": "Document multipart part ordering contract",
  "summary": "Describe ordered part identifiers and completion manifest.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "s3-multipart",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Parts can be sent independently."
}
-->

# Document multipart part ordering contract

**Use when.** Parts can be sent independently.

**Problem.** Readers concatenate according to arrival order.

**Practice.** Describe ordered part identifiers and completion manifest.

**Example (illustrative).** Parts 1 through 3 are listed in sequence.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Verify assembled fixture bytes.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
