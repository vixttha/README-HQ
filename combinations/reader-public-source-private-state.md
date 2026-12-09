<!-- catalog
{
  "title": "Public Source vs. Private State",
  "summary": "Separate publicly visible implementation from private adopter-owned state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "reader-design",
    "identity"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "distinguish-source-from-the-shipped-product",
    "license-and-reuse-link",
    "scope-boundaries",
    "map-application-files-by-purpose"
  ]
}
-->

# Public Source vs. Private State

**Reader task.** Separate publicly visible implementation from private adopter-owned state.

**Use when.** Separate publicly visible implementation from private adopter-owned state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Distinguish source from the shipped product](../techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. |
| [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |
| [Scope boundaries](../techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. |
| [Map application files by purpose](../techniques/map-application-files-by-purpose.md) | List the locations for user data, configuration, runtime state, and cache on supported platforms. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Separate publicly visible implementation from private adopter-owned state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C07; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
