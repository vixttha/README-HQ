<!-- catalog
{
  "title": "Explain intentionally divergent client render phase",
  "summary": "Describe the initial shared rendering and subsequent client-only update.",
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
  "use_when": "A feature depends on browser-only state."
}
-->

# Explain intentionally divergent client render phase

**Use when.** A feature depends on browser-only state.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Describe the initial shared rendering and subsequent client-only update.

**Example (illustrative).** A preference appears after mounting rather than during server output.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare initial HTML and settled UI.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
