<!-- catalog
{
  "title": "Document hosted documentation builder image identity",
  "summary": "Link the host build configuration and name its intended base image.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "readthedocs-build",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A docs host uses a configurable build image."
}
-->

# Document hosted documentation builder image identity

**Use when.** A docs host uses a configurable build image.

**Problem.** A local preview passes while the hosted builder lacks the same toolchain.

**Practice.** Link the host build configuration and name its intended base image.

**Example (illustrative).** A docs build targets a particular supported Ubuntu image.

**Limits.** Inspect the hosted build configuration and logs for the intended version. Local preview dependencies and hosted job overrides may differ; do not expose credentials in build diagnostics. The example is illustrative, not an executed result.

**Result to check.** Inspect the hosted build log for its selected image.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/config-file/v2.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
