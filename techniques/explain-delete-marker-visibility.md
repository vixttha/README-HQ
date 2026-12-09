<!-- catalog
{
  "title": "Explain delete marker visibility",
  "summary": "Describe current visibility separately from retained versions.",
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
  "use_when": "Versioned storage uses delete markers."
}
-->

# Explain delete marker visibility

**Use when.** Versioned storage uses delete markers.

**Problem.** A missing current object is mistaken for erased history.

**Practice.** Describe current visibility separately from retained versions.

**Example (illustrative).** A deleted test key has an earlier version.

**Limits.** Use a disposable versioned bucket and exact object version IDs. Delete markers, lifecycle rules and retained versions have separate effects; do not remove live objects or assume suspension erases history. The example is illustrative, not an executed result.

**Result to check.** List versions without changing data.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
