<!-- catalog
{
  "title": "Show asynchronous fallback and resolved component states",
  "summary": "Illustrate both pending and completed user-visible states.",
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
  "use_when": "A component uses a loading boundary."
}
-->

# Show asynchronous fallback and resolved component states

**Use when.** A component uses a loading boundary.

**Problem.** A screenshot of the loaded state cannot help distinguish expected loading from a stalled request.

**Practice.** Illustrate both pending and completed user-visible states.

**Example (illustrative).** The report panel first shows a skeleton then data.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Delay a fixture response and observe both states.

**Evidence.** [Primary research lead](https://react.dev/reference/react/Suspense). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
