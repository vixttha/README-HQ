<!-- catalog
{
  "title": "Document browser database upgrade transaction boundary",
  "summary": "Explain when structural migrations can execute.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "indexeddb",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A client changes object stores or indexes."
}
-->

# Document browser database upgrade transaction boundary

**Use when.** A client changes object stores or indexes.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain when structural migrations can execute.

**Example (illustrative).** A new index is created during the version upgrade.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Open a previous fixture version and inspect migrated stores.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
