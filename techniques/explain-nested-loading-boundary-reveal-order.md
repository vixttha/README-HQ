<!-- catalog
{
  "title": "Explain nested loading boundary reveal order",
  "summary": "Document which content can appear while another region remains pending.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "react-suspense",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interface has independent asynchronous regions."
}
-->

# Explain nested loading boundary reveal order

**Use when.** An interface has independent asynchronous regions.

**Problem.** A reader may wait for the whole interface even though an independent section is ready.

**Practice.** Document which content can appear while another region remains pending.

**Example (illustrative).** A profile header appears before its activity list.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Resolve fixture resources in different orders.

**Evidence.** [Primary research lead](https://react.dev/reference/react/Suspense). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
