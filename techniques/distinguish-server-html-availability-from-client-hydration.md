<!-- catalog
{
  "title": "Distinguish server HTML availability from client hydration",
  "summary": "Explain when static content becomes interactive and the expected readiness signal.",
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
  "use_when": "Server rendering is enabled."
}
-->

# Distinguish server HTML availability from client hydration

**Use when.** Server rendering is enabled.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain when static content becomes interactive and the expected readiness signal.

**Example (illustrative).** A page title appears before its button is wired.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Test a control after hydration completes.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
