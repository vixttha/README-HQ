<!-- catalog
{
  "title": "State Preservation and Removal",
  "summary": "Explain removal boundaries and restoration for persistent application state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "reader-design",
    "adoption"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "explain-what-uninstall-removes-and-retains",
    "map-application-files-by-purpose",
    "show-a-restore-check-against-a-separate-destination",
    "diagnostic-decision-guide"
  ]
}
-->

# State Preservation and Removal

**Reader task.** Explain removal boundaries and restoration for persistent application state.

**Use when.** Explain removal boundaries and restoration for persistent application state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Explain what uninstall removes and retains](../techniques/explain-what-uninstall-removes-and-retains.md) | State which commands or files uninstall removes and what happens to data, configuration, caches, or installed components. |
| [Map application files by purpose](../techniques/map-application-files-by-purpose.md) | List the locations for user data, configuration, runtime state, and cache on supported platforms. |
| [Show a restore check against a separate destination](../techniques/show-a-restore-check-against-a-separate-destination.md) | Pair a backup path with a small restore exercise into a separate destination and show what to inspect in the restored copy. |
| [Diagnostic decision guide](../techniques/diagnostic-decision-guide.md) | Route different symptoms to the relevant fix instead of listing generic troubleshooting. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Explain removal boundaries and restoration for persistent application state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C30; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
