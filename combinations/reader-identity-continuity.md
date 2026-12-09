<!-- catalog
{
  "title": "Persistent Identity and Workspace Continuity",
  "summary": "Explain source identity through repository changes and independent workspace navigation.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "portfolio",
    "continuity"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "explain-identity-across-renames-and-transfers",
    "document-independent-branch-workspace-directory",
    "snapshot-source-identity",
    "explain-where-project-decisions-are-made"
  ]
}
-->

# Persistent Identity and Workspace Continuity

**Reader task.** Explain source identity through repository changes and independent workspace navigation.

**Use when.** Explain source identity through repository changes and independent workspace navigation. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Explain identity across renames and transfers](../techniques/explain-identity-across-renames-and-transfers.md) | Document the authoritative identity used to reconcile a renamed or moved object, how aliases are tracked and what happens when identity cannot be established. Distinguish new objects from moved ones. |
| [Document an independent branch workspace directory](../techniques/document-independent-branch-workspace-directory.md) | List actual project-local branch destinations, their roles and lifecycle status. Keep independent tools distinct from runtime dependencies and exclude temporary or retired branches from active navi... |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Explain where project decisions are made](../techniques/explain-where-project-decisions-are-made.md) | Link a project’s governance and identify who makes major decisions. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Explain source identity through repository changes and independent workspace navigation. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** New library proposal derived from the distinct documentation gaps found during the import. Composition proposal, not a verified reader outcome.
