<!-- catalog
{
  "title": "Browser storage recovery",
  "summary": "Identify the correct local instance and the supported recovery path.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "pwa",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-installed-web-app-instance-boundary",
    "document-browser-storage-eviction-risk",
    "map-application-files-by-purpose",
    "show-a-restore-check-against-a-separate-destination"
  ]
}
-->

# Browser storage recovery

**Reader task.** Identify the correct local instance and the supported recovery path.

**Use when.** A pwa project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document installed web app instance boundaries](../techniques/document-installed-web-app-instance-boundary.md) | Name the browser/profile/origin context used by the app and explain when another installation will not share state. |
| [Document browser storage eviction risk](../techniques/document-browser-storage-eviction-risk.md) | Distinguish best-effort persistence from a backup; name supported export and restoration routes where they exist. |
| [Map application files by purpose](../techniques/map-application-files-by-purpose.md) | List the locations for user data, configuration, runtime state, and cache on supported platforms. |
| [Show a restore check against a separate destination](../techniques/show-a-restore-check-against-a-separate-destination.md) | Pair a backup path with a small restore exercise into a separate destination and show what to inspect in the restored copy. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Identify the correct local instance and the supported recovery path. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
