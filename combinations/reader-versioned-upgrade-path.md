<!-- catalog
{
  "title": "Versioned Upgrade Path",
  "summary": "Select the correct version-specific upgrade and data compatibility route.",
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
    "upgrade-or-migration-route",
    "give-readers-an-upgrade-preflight",
    "state-which-saved-data-a-release-can-open",
    "send-readers-to-docs-for-their-installed-version"
  ]
}
-->

# Versioned Upgrade Path

**Reader task.** Select the correct version-specific upgrade and data compatibility route.

**Use when.** Select the correct version-specific upgrade and data compatibility route. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Upgrade or migration route](../techniques/upgrade-or-migration-route.md) | Name the starting version, intended destination, and relevant migration guide. |
| [Give readers an upgrade preflight](../techniques/give-readers-an-upgrade-preflight.md) | Link a compatibility check readers can run before an upgrade changes their existing installation. |
| [State which saved data a release can open](../techniques/state-which-saved-data-a-release-can-open.md) | Name which older saves, archives, or project files the new version can read, and describe rollback separately where supported. |
| [Send readers to docs for their installed version](../techniques/send-readers-to-docs-for-their-installed-version.md) | Label stable and development docs links so readers can match them to the version they are using. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Select the correct version-specific upgrade and data compatibility route. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C27; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
