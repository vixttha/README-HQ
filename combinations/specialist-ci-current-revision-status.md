<!-- catalog
{
  "title": "CI current revision status",
  "summary": "Distinguish superseded runs from completed results for the current revision.",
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
    "document-superseded-workflow-run-semantics",
    "snapshot-source-identity",
    "claim-scope-labels",
    "combined-commit-proof"
  ]
}
-->

# CI current revision status

**Reader task.** Distinguish superseded runs from completed results for the current revision.

**Use when.** A ci project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document superseded workflow run semantics](../techniques/document-superseded-workflow-run-semantics.md) | Explain concurrency group behavior and which exact revision has a completed result. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Combined-commit proof](../techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Distinguish superseded runs from completed results for the current revision. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
