<!-- catalog
{
  "title": "Claim-to-Proof Map",
  "summary": "Tie significant product claims to actual bounded verification.",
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
    "map-each-claim-to-the-check-that-can-reproduce-it",
    "permanent-proof-links",
    "claim-scope-labels",
    "declared-versus-observed-evidence"
  ]
}
-->

# Claim-to-Proof Map

**Reader task.** Tie significant product claims to actual bounded verification.

**Use when.** Tie significant product claims to actual bounded verification. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Map each claim to the check that can reproduce it](../techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) | Pair the claim or reported result with its command, expected outcome, and the data it produces. |
| [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Tie significant product claims to actual bounded verification. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C31; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
