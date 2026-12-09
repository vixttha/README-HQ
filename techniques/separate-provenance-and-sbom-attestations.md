<!-- catalog
{
  "title": "Separate provenance and SBOM attestations",
  "summary": "Identify whether each attestation describes build origin or component inventory and link its specific verification route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "supply-chain"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project publishes multiple types of artifact attestation."
}
-->

# Separate provenance and SBOM attestations

**Use when.** A project publishes multiple types of artifact attestation.

**Problem.** A project publishes multiple types of artifact attestation. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Identify whether each attestation describes build origin or component inventory and link its specific verification route.

**Example (illustrative).** A binary has a build provenance attestation and a separately identified SBOM attestation.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Verify the actual attestation types and subject digest for a retained artifact.

**Evidence.** Primary guidance: [attest documentation](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations). This is a proposed README adaptation, not an independently observed reader outcome.
