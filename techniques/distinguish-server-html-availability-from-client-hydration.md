<!-- catalog
{
  "title": "Distinguish server HTML availability from client hydration",
  "summary": "Explain when static content becomes interactive and the expected readiness signal.",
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
  "use_when": "Server rendering is enabled."
}
-->

# Distinguish server HTML availability from client hydration

**Use when.** Server rendering is enabled.

**Problem.** A server-rendered page can look ready while its controls are not interactive.

**Practice.** Explain when static content becomes interactive and the expected readiness signal.

**Example (illustrative).** A page title appears before its button is wired.

**Limits.** Match the supported React release and actual server/client inputs. A visible server-rendered page is not proof of hydration or interaction; check recoverable errors and user-visible behavior. The example is illustrative, not an executed result.

**Result to check.** Test a control after hydration completes.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://react.dev/reference/react-dom/client/hydrateRoot). React hydrateRoot documents server HTML/client interaction distinction. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Reference](https://react.dev/reference/react-dom/client/hydrateRoot). Hydration attaches React to existing server-generated markup; interactive readiness must be checked. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
