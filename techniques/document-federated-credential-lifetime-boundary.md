<!-- catalog
{
  "title": "Document federated credential lifetime boundary",
  "summary": "State when the job obtains temporary credentials and how long-running tasks renew them if supported.",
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
  "use_when": "A deployment exchanges workload identity for temporary access."
}
-->

# Document federated credential lifetime boundary

**Use when.** A deployment exchanges workload identity for temporary access.

**Problem.** Readers reuse credentials beyond their supported session.

**Practice.** State when the job obtains temporary credentials and how long-running tasks renew them if supported.

**Example (illustrative).** A later deployment job authenticates independently rather than storing a prior token.

**Limits.** Use a test workload and provider trust policy. Token issuance, subject/audience matching and cloud permissions are separate; never expose live tokens or broaden production access to demonstrate behavior. The example is illustrative, not an executed result.

**Result to check.** Verify the documented authentication occurs in each authorized job.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
