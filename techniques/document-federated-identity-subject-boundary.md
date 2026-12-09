<!-- catalog
{
  "title": "Document federated identity subject boundary",
  "summary": "Name the approved repository, ref or environment represented in the trust rule.",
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
  "use_when": "A cloud trust policy restricts CI identities."
}
-->

# Document federated identity subject boundary

**Use when.** A cloud trust policy restricts CI identities.

**Problem.** A workflow on another branch may fail authentication unexpectedly.

**Practice.** Name the approved repository, ref or environment represented in the trust rule.

**Example (illustrative).** Only the staging environment can assume the staging role.

**Limits.** Use a test workload and provider trust policy. Token issuance, subject/audience matching and cloud permissions are separate; never expose live tokens or broaden production access to demonstrate behavior. The example is illustrative, not an executed result.

**Result to check.** Inspect the trust rule and verify the authorized test environment.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
