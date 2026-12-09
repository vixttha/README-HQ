<!-- catalog
{
  "title": "Explain blocked browser database upgrade recovery",
  "summary": "Describe why a new version can wait and how supported clients release connections.",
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
  "use_when": "Open tabs retain older database connections."
}
-->

# Explain blocked browser database upgrade recovery

**Use when.** Open tabs retain older database connections.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Describe why a new version can wait and how supported clients release connections.

**Example (illustrative).** An old tab closes its database connection on version change.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Open two test tabs and observe migration progress.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
