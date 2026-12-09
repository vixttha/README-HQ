<!-- catalog
{
  "title": "Distinguish request success from transaction completion",
  "summary": "Describe the event that establishes successful transaction completion.",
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
  "use_when": "A client issues writes inside a database transaction."
}
-->

# Distinguish request success from transaction completion

**Use when.** A client issues writes inside a database transaction.

**Problem.** A successful request can be followed by a transaction abort; the UI may announce a save that did not commit.

**Practice.** Describe the event that establishes successful transaction completion.

**Example (illustrative).** A write request succeeds before the transaction settles.

**Limits.** Use a supported browser and disposable origin/database. Request success, transaction commit and disk durability are distinct; test schema upgrades without touching real user data. The example is illustrative, not an executed result.

**Result to check.** On a disposable origin, record a successful request followed by an explicit transaction abort, then compare it with a transaction complete event; assert the UI marks success only at the documented boundary.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event). MDN distinguishes commit from individual requests. Completion is not a universal guarantee of physical disk durability. No target execution is asserted.

**Source reconciliation (2026-12-08).** [complete event](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event). The event follows successful commit; it is not proof of universal physical-disk durability. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
