<!-- catalog
{
  "title": "Distinguish token issuance permission from cloud authorization",
  "summary": "Document the CI token permission and the separate provider trust and resource permissions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "oidc-deployment",
    "research-expansion",
    "expansion-v014",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A CI deployment uses workload identity federation."
}
-->

# Distinguish token issuance permission from cloud authorization

**Use when.** A CI deployment uses workload identity federation.

**Problem.** Readers assume allowing a token automatically grants cloud access.

**Practice.** Document the CI token permission and the separate provider trust and resource permissions.

**Example (illustrative).** A job obtains an identity token but the test cloud role controls access.

**Limits.** Use a test workload and provider trust policy. Token issuance, subject/audience matching and cloud permissions are separate; never expose live tokens or broaden production access to demonstrate behavior. The example is illustrative, not an executed result.

**Result to check.** Verify a permitted test operation and a denied operation outside the role.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
