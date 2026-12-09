<!-- catalog
{
  "title": "Document chart values schema validation route",
  "summary": "Link the schema and show a harmless local values validation route.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "helm-charts",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A chart provides a schema for accepted values."
}
-->

# Document chart values schema validation route

**Use when.** A chart provides a schema for accepted values.

**Problem.** Users learn about invalid configuration only during deployment.

**Practice.** Link the schema and show a harmless local values validation route.

**Example (illustrative).** A fixture with an incorrect value type fails chart linting.

**Limits.** Use the actual chart version, application version and Helm release. Linting/rendering is not cluster execution; use a disposable namespace for deployment and do not expose values containing secrets. The example is illustrative, not an executed result.

**Result to check.** Run validation on valid and invalid fixture values.

**Evidence.** [Primary research lead](https://github.com/helm/helm-www/blob/main/versioned_docs/version-3/topics/charts.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
