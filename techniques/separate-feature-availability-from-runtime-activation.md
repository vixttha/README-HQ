<!-- catalog
{
  "title": "Separate feature availability from runtime activation",
  "summary": "Describe compile-time inclusion and the separate runtime condition for using the feature.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build includes optional code that still requires runtime configuration."
}
-->

# Separate feature availability from runtime activation

**Use when.** A build includes optional code that still requires runtime configuration.

**Problem.** A build includes optional code that still requires runtime configuration. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe compile-time inclusion and the separate runtime condition for using the feature.

**Example (illustrative).** A build includes an adapter but it activates only when configured.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Build with the feature and inspect runtime behavior with and without configuration.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
