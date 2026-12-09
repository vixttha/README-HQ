<!-- catalog
{
  "title": "Artifact attestation selection",
  "summary": "Verify the artifact against the relevant attestation type and subject identity.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "supply-chain",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "separate-provenance-and-sbom-attestations",
    "artifact-verification-instructions",
    "show-how-to-verify-the-artifact-s-producer",
    "snapshot-source-identity"
  ]
}
-->

# Artifact attestation selection

**Reader task.** Verify the artifact against the relevant attestation type and subject identity.

**Use when.** A supply-chain project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Separate provenance and SBOM attestations](../techniques/separate-provenance-and-sbom-attestations.md) | Identify whether each attestation describes build origin or component inventory and link its specific verification route. |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Show how to verify the artifact’s producer](../techniques/show-how-to-verify-the-artifact-s-producer.md) | Where a release provides a signed attestation, show how to verify it against the expected repository or workflow. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Verify the artifact against the relevant attestation type and subject identity. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
