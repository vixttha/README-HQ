<!-- catalog
{
  "title": "Separate read only schema annotation from access enforcement",
  "summary": "Explain annotation meaning and independently enforced write policy.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "json-schema-annotations",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema labels response fields as read-only."
}
-->

# Separate read only schema annotation from access enforcement

**Use when.** A schema labels response fields as read-only.

**Problem.** Readers treat metadata as an authorization mechanism.

**Practice.** Explain annotation meaning and independently enforced write policy.

**Example (illustrative).** A server-managed ID appears in responses.

**Limits.** Annotations such as defaults, examples and read-only labels are not automatic mutation or authorization rules. Verify the actual application's behavior separately from schema validation. The example is illustrative, not an executed result.

**Result to check.** Verify the actual API rejects prohibited writes.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/annotations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
