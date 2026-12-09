<!-- catalog
{
  "title": "Document unique identifier prefix across roots",
  "summary": "Specify how generated IDs remain consistent and distinct across roots.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "react-hydration",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A page contains multiple independently hydrated roots."
}
-->

# Document unique identifier prefix across roots

**Use when.** A page contains multiple independently hydrated roots.

**Problem.** Independent roots can generate colliding IDs or mismatched server/client IDs, breaking label associations.

**Practice.** Specify how generated IDs remain consistent and distinct across roots.

**Example (illustrative).** Two widgets use separate stable prefixes.

**Limits.** Match the supported React release and actual server/client inputs. A visible server-rendered page is not proof of hydration or interaction; check recoverable errors and user-visible behavior. The example is illustrative, not an executed result.

**Result to check.** Inspect document IDs and label associations.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://react.dev/reference/react/useId). React useId guidance describes matching server and client prefixes. Live reference. No target execution is asserted.
