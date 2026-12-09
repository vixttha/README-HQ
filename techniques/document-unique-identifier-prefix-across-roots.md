<!-- catalog
{
  "title": "Document unique identifier prefix across roots",
  "summary": "Specify how generated IDs remain consistent and distinct across roots.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "react-hydration",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A page contains multiple independently hydrated roots."
}
-->

# Document unique identifier prefix across roots

**Use when.** A page contains multiple independently hydrated roots.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Specify how generated IDs remain consistent and distinct across roots.

**Example (illustrative).** Two widgets use separate stable prefixes.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect document IDs and label associations.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
