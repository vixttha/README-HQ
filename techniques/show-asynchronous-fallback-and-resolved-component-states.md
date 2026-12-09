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

**Limits.** Use a controlled asynchronous fixture and the actual supported React version. Loading, stale-content transition and boundary reset behavior depend on how components and data are integrated. The example is illustrative, not an executed result.

**Result to check.** Delay a fixture response and observe both states.

**Evidence.** [Primary research lead](https://react.dev/reference/react/Suspense). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
