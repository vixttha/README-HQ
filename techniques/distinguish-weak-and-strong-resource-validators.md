<!-- catalog
{
  "title": "Distinguish weak and strong resource validators",
  "summary": "State which validator is suitable for representation comparison and which operations require stronger identity.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "http-validation",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interface exposes weak or strong entity tags."
}
-->

# Distinguish weak and strong resource validators

**Use when.** An interface exposes weak or strong entity tags.

**Problem.** A client assumes all validators establish byte-for-byte identity.

**Practice.** State which validator is suitable for representation comparison and which operations require stronger identity.

**Example (illustrative).** A weak tag is used for read validation, not as evidence of exact download bytes.

**Limits.** Match representation identity and the supported HTTP precondition semantics. Weak validators do not establish byte equality; use disposable resources and avoid overwriting live concurrent changes. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual validator and confirm the documented comparison.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
