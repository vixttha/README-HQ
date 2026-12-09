<!-- catalog
{
  "title": "Document version-specific retention costs",
  "summary": "Include noncurrent versions in storage planning.",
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
  "use_when": "Multiple historical object versions accumulate."
}
-->

# Document version-specific retention costs

**Use when.** Multiple historical object versions accumulate.

**Problem.** Maintainers estimate storage only from current objects.

**Practice.** Include noncurrent versions in storage planning.

**Example (illustrative).** Track current and retained test object sizes.

**Limits.** Use a disposable versioned bucket and exact object version IDs. Delete markers, lifecycle rules and retained versions have separate effects; do not remove live objects or assume suspension erases history. The example is illustrative, not an executed result.

**Result to check.** Compare inventory with lifecycle configuration.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
