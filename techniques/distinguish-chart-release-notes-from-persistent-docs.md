<!-- catalog
{
  "title": "Distinguish chart release notes from persistent docs",
  "summary": "Keep immediate next actions in the notes and link enduring setup and recovery instructions.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "helm-charts",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A chart prints notes during install or status."
}
-->

# Distinguish chart release notes from persistent docs

**Use when.** A chart prints notes during install or status.

**Problem.** Operators lose important explanations when relying on ephemeral terminal output.

**Practice.** Keep immediate next actions in the notes and link enduring setup and recovery instructions.

**Example (illustrative).** Install notes show the service address and link the configuration guide.

**Limits.** Use the actual chart version, application version and Helm release. Linting/rendering is not cluster execution; use a disposable namespace for deployment and do not expose values containing secrets. The example is illustrative, not an executed result.

**Result to check.** Inspect rendered notes and confirm each reference resolves.

**Evidence.** [Primary research lead](https://github.com/helm/helm-www/blob/main/versioned_docs/version-3/topics/charts.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
