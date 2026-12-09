<!-- catalog
{
  "title": "Separate build secrets from runtime configuration",
  "summary": "Describe approved transient build-secret input and separately identify runtime variables; omit real secret values.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "containers",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build requires credentials distinct from application configuration."
}
-->

# Separate build secrets from runtime configuration

**Use when.** A build requires credentials distinct from application configuration.

**Problem.** A build requires credentials distinct from application configuration. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Describe approved transient build-secret input and separately identify runtime variables; omit real secret values.

**Example (illustrative).** A private dependency credential is passed through the supported build-secret mechanism, not a Docker build argument.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Use a dummy secret in a disposable build and check that documented handling avoids intentional embedding.

**Evidence.** Primary guidance: [stages documentation](https://docs.docker.com/guides/lab-building-images/). This is a proposed README adaptation, not an independently observed reader outcome.
