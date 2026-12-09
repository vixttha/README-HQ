<!-- catalog
{
  "title": "Exact Revision Replay",
  "summary": "Reproduce a named result from the correct revision at the appropriate depth.",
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
    "exact-revision-walkthrough",
    "snapshot-source-identity",
    "expected-output-contract",
    "offer-a-smoke-test-and-a-full-reproduction-separately"
  ]
}
-->

# Exact Revision Replay

**Reader task.** Reproduce a named result from the correct revision at the appropriate depth.

**Use when.** Reproduce a named result from the correct revision at the appropriate depth. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [Offer a smoke test and a full reproduction separately](../techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Reproduce a named result from the correct revision at the appropriate depth. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C32; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
