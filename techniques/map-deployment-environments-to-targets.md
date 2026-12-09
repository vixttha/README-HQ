<!-- catalog
{
  "title": "Map deployment environments to targets",
  "summary": "Explain actual environment names, target destinations and environment-specific restrictions without exposing secrets.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "ci"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A workflow can deploy to different environments."
}
-->

# Map deployment environments to targets

**Use when.** A workflow can deploy to different environments.

**Problem.** A workflow can deploy to different environments. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain actual environment names, target destinations and environment-specific restrictions without exposing secrets.

**Example (illustrative).** Staging deploys to a test endpoint; production is a different named environment.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare the documented mapping with workflow configuration and a nonproduction deployment record.

**Evidence.** Primary guidance: [env documentation](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments). This is a proposed README adaptation, not an independently observed reader outcome.
