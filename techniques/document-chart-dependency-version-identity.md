<!-- catalog
{
  "title": "Document chart dependency version identity",
  "summary": "Link the dependency declaration and lock information when present.",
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
  "use_when": "A chart includes separately maintained subcharts."
}
-->

# Document chart dependency version identity

**Use when.** A chart includes separately maintained subcharts.

**Problem.** Readers cannot determine which dependency versions are packaged.

**Practice.** Link the dependency declaration and lock information when present.

**Example (illustrative).** A release identifies the database subchart version independently.

**Limits.** Use the actual chart version, application version and Helm release. Linting/rendering is not cluster execution; use a disposable namespace for deployment and do not expose values containing secrets. The example is illustrative, not an executed result.

**Result to check.** Inspect packaged dependencies and compare the declared revision.

**Evidence.** [Primary research lead](https://github.com/helm/helm-www/blob/main/versioned_docs/version-3/topics/charts.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
