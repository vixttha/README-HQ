<!-- catalog
{
  "title": "Expose object version identifiers in recovery examples",
  "summary": "Show how to identify the exact version used in a recovery.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "s3-versioning",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A bucket retains object versions."
}
-->

# Expose object version identifiers in recovery examples

**Use when.** A bucket retains object versions.

**Problem.** An object key alone cannot identify historical content.

**Practice.** Show how to identify the exact version used in a recovery.

**Example (illustrative).** Record a test object's version ID in the manifest.

**Limits.** Use a disposable versioned bucket and exact object version IDs. Delete markers, lifecycle rules and retained versions have separate effects; do not remove live objects or assume suspension erases history. The example is illustrative, not an executed result.

**Result to check.** Read the recorded version and compare bytes.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
