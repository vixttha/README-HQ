<!-- catalog
{
  "title": "Test Coverage Without Inflation",
  "summary": "Separate what tests actually establish from broader untested claims.",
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
    "offer-a-smoke-test-and-a-full-reproduction-separately",
    "turn-examples-into-regression-tests",
    "declared-versus-observed-evidence",
    "claim-scope-labels"
  ]
}
-->

# Test Coverage Without Inflation

**Reader task.** Separate what tests actually establish from broader untested claims.

**Use when.** Separate what tests actually establish from broader untested claims. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Offer a smoke test and a full reproduction separately](../techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. |
| [Turn examples into regression tests](../techniques/turn-examples-into-regression-tests.md) | Generate test cases from examples in the maintained documentation source so changing an example also changes what gets tested. |
| [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Separate what tests actually establish from broader untested claims. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C36; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
