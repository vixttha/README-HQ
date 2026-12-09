<!-- catalog
{
  "title": "Document identity token audience agreement",
  "summary": "State the audience the integration requests and the value accepted by the trust configuration.",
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
  "use_when": "A CI job requests a token for a cloud provider."
}
-->

# Document identity token audience agreement

**Use when.** A CI job requests a token for a cloud provider.

**Problem.** An audience mismatch looks like invalid credentials.

**Practice.** State the audience the integration requests and the value accepted by the trust configuration.

**Example (illustrative).** The staging identity provider expects its configured audience.

**Limits.** Use a test workload and provider trust policy. Token issuance, subject/audience matching and cloud permissions are separate; never expose live tokens or broaden production access to demonstrate behavior. The example is illustrative, not an executed result.

**Result to check.** Inspect the integration settings without exposing a live token.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
