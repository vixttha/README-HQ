<!-- catalog
{
  "title": "Distinguish multipart upload completion from part transfer",
  "summary": "Document the completion operation and final object check.",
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
  "use_when": "Large uploads are assembled from parts."
}
-->

# Distinguish multipart upload completion from part transfer

**Use when.** Large uploads are assembled from parts.

**Problem.** Readers report success after uploading the last part.

**Practice.** Document the completion operation and final object check.

**Example (illustrative).** Complete the test upload using its part manifest.

**Limits.** Use a disposable bucket and non-sensitive data. Complete-upload state, part ordering and checksum semantics depend on the selected operation; do not treat every multipart ETag as a content hash. The example is illustrative, not an executed result.

**Result to check.** Read the completed object and validate size.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
