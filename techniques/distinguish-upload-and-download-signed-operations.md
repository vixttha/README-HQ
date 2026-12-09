<!-- catalog
{
  "title": "Distinguish upload and download signed operations",
  "summary": "Document method and required request conditions.",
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
  "use_when": "A signed URL authorizes a particular request."
}
-->

# Distinguish upload and download signed operations

**Use when.** A signed URL authorizes a particular request.

**Problem.** Readers use a download example for uploads.

**Practice.** Document method and required request conditions.

**Example (illustrative).** A test upload uses its designated PUT URL.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Upload a harmless fixture using only the intended URL.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
