<!-- catalog
{
  "title": "Document worker cache version cleanup",
  "summary": "Explain when obsolete caches are retired and what data is unaffected.",
  "tasks": [
    "handoff",
    "quickstart",
    "first-result"
  ],
  "tags": [
    "service-worker",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An offline application creates versioned caches."
}
-->

# Document worker cache version cleanup

**Use when.** An offline application creates versioned caches.

**Problem.** Old caches may consume storage or serve incompatible assets if update cleanup is unclear.

**Practice.** Explain when obsolete caches are retired and what data is unaffected.

**Example (illustrative).** A new application cache replaces its previous named cache.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect caches after a controlled update.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
