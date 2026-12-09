<!-- catalog
{
  "title": "Document key path and generated key choices",
  "summary": "Explain inline keys, out-of-line keys or generated keys as applicable.",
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
  "use_when": "A browser store assigns record identifiers."
}
-->

# Document key path and generated key choices

**Use when.** A browser store assigns record identifiers.

**Problem.** A writer may supply a key incompatible with the object store definition and fail the write.

**Practice.** Explain inline keys, out-of-line keys or generated keys as applicable.

**Example (illustrative).** An object store derives keys from its id field.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Insert a fixture and inspect its key.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
