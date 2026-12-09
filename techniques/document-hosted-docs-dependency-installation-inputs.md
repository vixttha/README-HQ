<!-- catalog
{
  "title": "Document hosted docs dependency installation inputs",
  "summary": "Identify the exact docs requirements or environment file used by the host.",
  "tasks": [
    "handoff",
    "quickstart"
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
  "use_when": "A docs platform installs build dependencies from configured files."
}
-->

# Document hosted docs dependency installation inputs

**Use when.** A docs platform installs build dependencies from configured files.

**Problem.** Maintainers update application dependencies without updating the actual docs build inputs.

**Practice.** Identify the exact docs requirements or environment file used by the host.

**Example (illustrative).** The docs builder installs a dedicated docs requirements file.

**Limits.** Inspect the hosted build configuration and logs for the intended version. Local preview dependencies and hosted job overrides may differ; do not expose credentials in build diagnostics. The example is illustrative, not an executed result.

**Result to check.** Inspect the build configuration and verify installed docs dependencies.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/config-file/v2.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
