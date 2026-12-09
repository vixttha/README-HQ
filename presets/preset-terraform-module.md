<!-- catalog
{
  "title": "Terraform module strategy",
  "summary": "A reusable infrastructure module with a real caller example and explicit state boundaries.",
  "tasks": [
    "overview",
    "quickstart",
    "handoff",
    "verification"
  ],
  "tags": [
    "terraform-module",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "specialist-terraform-provider-selection",
    "specialist-terraform-module-contract",
    "specialist-terraform-state-boundary",
    "specialist-terraform-change-review"
  ],
  "use_when": "A reusable infrastructure module with a real caller example and explicit state boundaries."
}
-->

# Terraform module strategy

**Use when.** A reusable infrastructure module with a real caller example and explicit state boundaries.

**Selected combinations.**

- [Terraform provider selection](../combinations/specialist-terraform-provider-selection.md) — Initialize a supported module without editing its internals.
- [Terraform module contract](../combinations/specialist-terraform-module-contract.md) — Interpret module inputs and outputs against the real contract.
- [Terraform state boundary](../combinations/specialist-terraform-state-boundary.md) — Inspect planned changes without exposing or accidentally replacing persistent state.
- [Infrastructure change review](../combinations/specialist-terraform-change-review.md) — Determine whether a proposed infrastructure change has a documented recovery route.

**Adaptation.** Resolve the preset and read the techniques before choosing homepage versus supporting guide content. Start from the target's actual project type and reader task. Skip inapplicable practices; do not invent capabilities, branding, or evidence.

**Result to check.** A reader can select the relevant first action and interpret its actual outcome and limitations. Inspect the applicable target sources and perform the relevant authorized checks.

**Evidence.** Proposed strategy; no target execution.
