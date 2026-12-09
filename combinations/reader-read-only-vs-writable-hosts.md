<!-- catalog
{
  "title": "Read-Only vs. Writable Hosts",
  "summary": "Distinguish supported read-only operations from authorized writes.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "reader-design",
    "adoption"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "concise-comparison-table",
    "claim-scope-labels",
    "show-how-to-enable-optional-capabilities",
    "scope-boundaries"
  ]
}
-->

# Read-Only vs. Writable Hosts

**Reader task.** Distinguish supported read-only operations from authorized writes.

**Use when.** Distinguish supported read-only operations from authorized writes. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Concise comparison table](../techniques/concise-comparison-table.md) | Present repeated choices in a table when readers need to compare the same attributes. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Show how to enable optional capabilities](../techniques/show-how-to-enable-optional-capabilities.md) | Identify what the base install enables and which feature flag or package extra enables each optional capability. |
| [Scope boundaries](../techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Distinguish supported read-only operations from authorized writes. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C25; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
