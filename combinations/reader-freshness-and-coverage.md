<!-- catalog
{
  "title": "Freshness and Coverage Boundaries",
  "summary": "Distinguish observed data from stale, partial or inaccessible source state.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "portfolio",
    "continuity"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "label-cached-data-freshness",
    "disclose-inventory-coverage-and-unknowns",
    "guest-or-offline-first-run",
    "claim-scope-labels"
  ]
}
-->

# Freshness and Coverage Boundaries

**Reader task.** Distinguish observed data from stale, partial or inaccessible source state.

**Use when.** Distinguish observed data from stale, partial or inaccessible source state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Label cached data freshness](../techniques/label-cached-data-freshness.md) | Distinguish last successful observation from attempted refresh and show when cached data may be stale. Document whether offline mode serves a prior snapshot and how to refresh. |
| [Disclose inventory coverage and unknowns](../techniques/disclose-inventory-coverage-and-unknowns.md) | State the actual discovery scope, attempted resources, successful retrieval, inaccessible or incomplete results and unknown population. Do not treat an unseen resource as absent. |
| [Guest or offline first run](../techniques/guest-or-offline-first-run.md) | Offer a first-use path with minimal account or network dependencies when supported. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Distinguish observed data from stale, partial or inaccessible source state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** New library proposal derived from the distinct documentation gaps found during the import. Composition proposal, not a verified reader outcome.
