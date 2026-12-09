<!-- catalog
{
  "title": "Distinguish multipart ETag from content checksum",
  "summary": "Identify the supported checksum mechanism and avoid universal ETag assumptions.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "Object metadata has multiple integrity signals."
}
-->

# Distinguish multipart ETag from content checksum

**Use when.** Object metadata has multiple integrity signals.

**Problem.** Readers treat every ETag as a plain MD5 digest.

**Practice.** Identify the supported checksum mechanism and avoid universal ETag assumptions.

**Example (illustrative).** Verify the stored checksum for a multipart fixture.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare documented checksum with local content.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
