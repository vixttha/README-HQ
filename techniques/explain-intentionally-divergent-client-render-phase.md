<!-- catalog
{
  "title": "Explain intentionally divergent client render phase",
  "summary": "Describe the initial shared rendering and subsequent client-only update.",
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
  "use_when": "A feature depends on browser-only state."
}
-->

# Explain intentionally divergent client render phase

**Use when.** A feature depends on browser-only state.

**Problem.** Reading browser-only state on the initial server render can yield markup the client cannot hydrate consistently.

**Practice.** Describe the initial shared rendering and subsequent client-only update.

**Example (illustrative).** A preference appears after mounting rather than during server output.

**Limits.** Match the supported React release and actual server/client inputs. A visible server-rendered page is not proof of hydration or interaction; check recoverable errors and user-visible behavior. The example is illustrative, not an executed result.

**Result to check.** Compare initial HTML and settled UI.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
