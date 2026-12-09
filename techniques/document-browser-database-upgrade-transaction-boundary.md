<!-- catalog
{
  "title": "Document browser database upgrade transaction boundary",
  "summary": "Explain when structural migrations can execute.",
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
  "use_when": "A client changes object stores or indexes."
}
-->

# Document browser database upgrade transaction boundary

**Use when.** A client changes object stores or indexes.

**Problem.** Creating or removing an object store outside an upgrade transaction fails.

**Practice.** Explain when structural migrations can execute.

**Example (illustrative).** A new index is created during the version upgrade.

**Limits.** Use a supported browser and disposable origin/database. Request success, transaction commit and disk durability are distinct; test schema upgrades without touching real user data. The example is illustrative, not an executed result.

**Result to check.** Open a previous fixture version and inspect migrated stores.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://www.w3.org/TR/2026/WD-IndexedDB-3-20261030/). Dated IndexedDB 3.0 Working Draft, section 2.7.3, describes upgrade transactions. Working draft status and browser support matter. No target execution is asserted.
