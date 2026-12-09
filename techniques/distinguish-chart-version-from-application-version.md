<!-- catalog
{
  "title": "Distinguish chart version from application version",
  "summary": "Show both version identities and how the deployed image is selected.",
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
  "use_when": "A Helm chart packages an independently versioned application."
}
-->

# Distinguish chart version from application version

**Use when.** A Helm chart packages an independently versioned application.

**Problem.** Readers interpret chart revision as the application release.

**Practice.** Show both version identities and how the deployed image is selected.

**Example (illustrative).** Chart 2.1 packages application 5.0.

**Limits.** Use the actual chart version, application version and Helm release. Linting/rendering is not cluster execution; use a disposable namespace for deployment and do not expose values containing secrets. The example is illustrative, not an executed result.

**Result to check.** Inspect chart metadata and the rendered image reference.

**Evidence.** [Primary research lead](https://github.com/helm/helm-www/blob/main/versioned_docs/version-3/topics/charts.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
