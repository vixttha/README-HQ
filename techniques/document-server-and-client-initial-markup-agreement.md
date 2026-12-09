<!-- catalog
{
  "title": "Document server and client initial markup agreement",
  "summary": "Identify the inputs that must agree at initial render.",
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
  "use_when": "A hydrated application uses data on both sides."
}
-->

# Document server and client initial markup agreement

**Use when.** A hydrated application uses data on both sides.

**Problem.** Different initial data on server and client can trigger hydration mismatches.

**Practice.** Identify the inputs that must agree at initial render.

**Example (illustrative).** The same locale and initial record are used on server and client.

**Limits.** Match the supported React release and actual server/client inputs. A visible server-rendered page is not proof of hydration or interaction; check recoverable errors and user-visible behavior. The example is illustrative, not an executed result.

**Result to check.** Check for hydration mismatch diagnostics.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://react.dev/reference/react-dom/client/hydrateRoot). React hydration caveats require matching initial markup. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Caveats](https://react.dev/reference/react-dom/client/hydrateRoot). Initial markup must match; recovery should not be treated as a correct rendering result. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
