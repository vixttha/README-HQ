<!-- catalog
{
  "title": "Identify hydration recoverable error observation",
  "summary": "Publish the diagnostic route without implying recovery proves correctness.",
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
  "use_when": "The client can recover from some initial rendering errors."
}
-->

# Identify hydration recoverable error observation

**Use when.** The client can recover from some initial rendering errors.

**Problem.** A recovered rendering error can hide a production mismatch without an obvious visual failure.

**Practice.** Publish the diagnostic route without implying recovery proves correctness.

**Example (illustrative).** A test captures recoverable errors with root options.

**Limits.** Match the supported React release and actual server/client inputs. A visible server-rendered page is not proof of hydration or interaction; check recoverable errors and user-visible behavior. The example is illustrative, not an executed result.

**Result to check.** Run the rendering fixture and inspect recorded errors.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://react.dev/reference/react-dom/client/hydrateRoot). React documents onRecoverableError; this supports diagnostics, not a fixture outcome. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Error logging in production](https://react.dev/reference/react-dom/client/hydrateRoot). The reference lists recoverable-error callbacks; an actual diagnostic fixture is still required. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
