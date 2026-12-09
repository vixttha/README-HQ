<!-- catalog
{
  "title": "Explain dependency feature forwarding",
  "summary": "Identify the wrapper feature and which dependency feature it enables.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A wrapper crate forwards selected features to a dependency."
}
-->

# Explain dependency feature forwarding

**Use when.** A wrapper crate forwards selected features to a dependency.

**Problem.** A wrapper crate forwards selected features to a dependency. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the wrapper feature and which dependency feature it enables.

**Example (illustrative).** A wrapper's TLS mode enables the corresponding dependency integration.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the resolved feature graph against the declared forwarding route.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
