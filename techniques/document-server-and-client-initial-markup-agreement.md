<!-- catalog
{
  "title": "Document server and client initial markup agreement",
  "summary": "Identify the inputs that must agree at initial render.",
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
  "use_when": "A hydrated application uses data on both sides."
}
-->

# Document server and client initial markup agreement

**Use when.** A hydrated application uses data on both sides.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Identify the inputs that must agree at initial render.

**Example (illustrative).** The same locale and initial record are used on server and client.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Check for hydration mismatch diagnostics.

**Evidence.** [Primary research lead](https://react.dev/reference/react-dom/client/hydrateRoot). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
