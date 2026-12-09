<!-- catalog
{
  "title": "Offline artifact verification",
  "summary": "Verify a retained artifact and trust inputs without network access.",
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
    "document-offline-attestation-trust-material",
    "show-how-to-prepare-an-offline-install",
    "artifact-verification-instructions",
    "expected-output-contract"
  ]
}
-->

# Offline artifact verification

**Reader task.** Verify a retained artifact and trust inputs without network access.

**Use when.** A supply-chain project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document offline attestation trust material](../techniques/document-offline-attestation-trust-material.md) | List the actual retained bundle and trusted-root inputs and the supported offline verification command. |
| [Show how to prepare an offline install](../techniques/show-how-to-prepare-an-offline-install.md) | Separate gathering dependencies on a connected machine from installing the staged set on the offline target. |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Verify a retained artifact and trust inputs without network access. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
