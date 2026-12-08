<!-- catalog
{
  "title": "Make every important claim traceable",
  "summary": "Follow a capability claim to an exact run or receipt, distinguishing historical evidence from new work.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "readme-hq",
    "documentation-design"
  ],
  "aliases": [
    "readme-hq-evidence design"
  ],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "claim-scope-labels",
    "declared-versus-observed-evidence",
    "exact-revision-walkthrough",
    "map-each-claim-to-the-check-that-can-reproduce-it",
    "combined-commit-proof",
    "permanent-proof-links",
    "snapshot-source-identity",
    "lightweight-link-verification",
    "human-guide-for-a-structured-inventory",
    "document-the-scripting-interface",
    "offer-a-smoke-test-and-a-full-reproduction-separately"
  ]
}
-->

# Make every important claim traceable

**Reader task.** Follow a capability claim to an exact run or receipt, distinguishing historical evidence from new work.

**Use when.** A repository-native toolkit needs this reader journey; select only applicable steps.

| Step | Technique | Contribution |
| --- | --- | --- |
| 1 | [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| 2 | [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |
| 3 | [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| 4 | [Map each claim to the check that can reproduce it](../techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) | Pair the claim or reported result with its command, expected outcome, and the data it produces. |
| 5 | [Combined-commit proof](../techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. |
| 6 | [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |
| 7 | [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| 8 | [Lightweight link verification](../techniques/lightweight-link-verification.md) | Check that critical relative targets and anchors resolve at the claimed revision. |
| 9 | [Human guide for a structured inventory](../techniques/human-guide-for-a-structured-inventory.md) | Pair a machine-readable manifest with an explanation of its reader-facing purpose. |
| 10 | [Document the scripting interface](../techniques/document-the-scripting-interface.md) | Show where scripts can find structured output and which outcomes return which exit codes. |
| 11 | [Offer a smoke test and a full reproduction separately](../techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. |

**Result to check.** Follow a capability claim to an exact run or receipt, distinguishing historical evidence from new work.

**Evidence.** Design based on pinned catalog 88feb6971d2f49c530535f09d0defb1e9e1808bf. The README HQ v0.0.7.1 documentation checkpoint is the intended first adaptation. No new reader-journey test is claimed yet.

**Limits.** This is a proposed reusable combination, not an authorization to publish, install, or enable additional tools. Omit irrelevant techniques. Evidence of individual techniques does not establish effectiveness of the combined route.
