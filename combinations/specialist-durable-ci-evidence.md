<!-- catalog
{
  "title": "Durable CI evidence",
  "summary": "Locate retained evidence without misrepresenting expired artifacts.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ci",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-ci-artifact-retention-window",
    "permanent-proof-links",
    "combined-commit-proof",
    "declared-versus-observed-evidence"
  ]
}
-->

# Durable CI evidence

**Reader task.** Locate retained evidence without misrepresenting expired artifacts.

**Use when.** A ci project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document CI artifact retention window](../techniques/document-ci-artifact-retention-window.md) | State when transient workflow artifacts may expire and where durable evidence is available if retained. |
| [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |
| [Combined-commit proof](../techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. |
| [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Locate retained evidence without misrepresenting expired artifacts. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
