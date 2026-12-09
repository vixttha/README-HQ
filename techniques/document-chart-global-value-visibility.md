<!-- catalog
{
  "title": "Document chart global value visibility",
  "summary": "Distinguish parent-only, subchart and global settings in the customization guide.",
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
  "use_when": "A chart uses values shared across its dependency hierarchy."
}
-->

# Document chart global value visibility

**Use when.** A chart uses values shared across its dependency hierarchy.

**Problem.** Readers set a value in a scope where it has no effect.

**Practice.** Distinguish parent-only, subchart and global settings in the customization guide.

**Example (illustrative).** A global image registry is read by participating subcharts.

**Limits.** Use the actual chart version, application version and Helm release. Linting/rendering is not cluster execution; use a disposable namespace for deployment and do not expose values containing secrets. The example is illustrative, not an executed result.

**Result to check.** Render a fixture and inspect the intended dependent resources.

**Evidence.** [Primary research lead](https://github.com/helm/helm-www/blob/main/versioned_docs/version-3/topics/charts.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
