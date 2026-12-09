<!-- catalog
{
  "title": "Distinguish generated reference signature from stable public signature",
  "summary": "Compare displayed signature with the public callable contract and explain any override.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "sphinx-autodoc",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Decorated or dynamically constructed functions appear in API docs."
}
-->

# Distinguish generated reference signature from stable public signature

**Use when.** Decorated or dynamically constructed functions appear in API docs.

**Problem.** Generated introspection may display implementation signatures instead of the intended interface.

**Practice.** Compare displayed signature with the public callable contract and explain any override.

**Example (illustrative).** A decorated function's reference shows its supported named arguments.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the generated page and run the documented call.

**Evidence.** [Primary research lead](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
