<!-- catalog
{
  "title": "Download Integrity",
  "summary": "Check artifact integrity, producer identity and applicable terms.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "reader-design",
    "evidence"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "artifact-verification-instructions",
    "show-how-to-verify-the-artifact-s-producer",
    "snapshot-source-identity",
    "license-and-reuse-link"
  ]
}
-->

# Download Integrity

**Reader task.** Check artifact integrity, producer identity and applicable terms.

**Use when.** Check artifact integrity, producer identity and applicable terms. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Show how to verify the artifact’s producer](../techniques/show-how-to-verify-the-artifact-s-producer.md) | Where a release provides a signed attestation, show how to verify it against the expected repository or workflow. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Check artifact integrity, producer identity and applicable terms. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C34; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
