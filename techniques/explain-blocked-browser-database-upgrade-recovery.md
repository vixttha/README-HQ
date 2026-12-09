<!-- catalog
{
  "title": "Explain blocked browser database upgrade recovery",
  "summary": "Describe why a new version can wait and how supported clients release connections.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "indexeddb",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Open tabs retain older database connections."
}
-->

# Explain blocked browser database upgrade recovery

**Use when.** Open tabs retain older database connections.

**Problem.** An old tab can hold a database connection that blocks a schema upgrade.

**Practice.** Describe why a new version can wait and how supported clients release connections.

**Example (illustrative).** An old tab closes its database connection on version change.

**Limits.** Use a supported browser and disposable origin/database. Request success, transaction commit and disk durability are distinct; test schema upgrades without touching real user data. The example is illustrative, not an executed result.

**Result to check.** In two disposable tabs, keep an old database connection open and request a newer version; record the blocked event, close the old connection, and observe the upgrade.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/blocked_event). MDN confirms open connections may block upgrades. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [blocked event](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/blocked_event). An open database connection can block a versionchange transaction. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
