<!-- catalog
{
  "title": "Container image strategy",
  "summary": "A published or source-built container image with clearly differentiated targets.",
  "tasks": [
    "overview",
    "quickstart",
    "handoff"
  ],
  "tags": [
    "container-image",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "specialist-container-reproducible-build",
    "specialist-container-credential-boundary",
    "specialist-container-first-run-state",
    "specialist-container-dev-production-difference"
  ],
  "use_when": "A published or source-built container image with clearly differentiated targets."
}
-->

# Container image strategy

**Use when.** A published or source-built container image with clearly differentiated targets.

**Selected combinations.**

- [Container reproducible build route](../combinations/specialist-container-reproducible-build.md) — Build the intended target from the correct checkout and recognize the output.
- [Container credential boundary](../combinations/specialist-container-credential-boundary.md) — Identify build credential handling and avoid publishing sensitive diagnostics.
- [Container first-run state](../combinations/specialist-container-first-run-state.md) — Start the intended image with appropriate disposable writable storage.
- [Container development and production targets](../combinations/specialist-container-dev-production-difference.md) — Choose the appropriate image target without treating development tooling as production functionality.

**Adaptation.** Resolve the preset and read the techniques before choosing homepage versus supporting guide content. Start from the target's actual project type and reader task. Skip inapplicable practices; do not invent capabilities, branding, or evidence.

**Result to check.** A reader can select the relevant first action and interpret its actual outcome and limitations. Inspect the applicable target sources and perform the relevant authorized checks.

**Evidence.** Proposed strategy; no target execution.
