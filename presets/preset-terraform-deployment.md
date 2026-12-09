<!-- catalog
{
  "title": "Stateful infrastructure deployment strategy",
  "summary": "An infrastructure deployment that manages durable resources and named target environments.",
  "tasks": [
    "overview",
    "quickstart",
    "handoff",
    "verification"
  ],
  "tags": [
    "terraform-deployment",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "specialist-terraform-provider-selection",
    "specialist-terraform-state-boundary",
    "specialist-terraform-change-review",
    "specialist-deployment-target-selection"
  ],
  "use_when": "An infrastructure deployment that manages durable resources and named target environments."
}
-->

# Stateful infrastructure deployment strategy

**Use when.** An infrastructure deployment that manages durable resources and named target environments.

**Selected combinations.**

- [Terraform provider selection](../combinations/specialist-terraform-provider-selection.md) — Initialize a supported module without editing its internals.
- [Terraform state boundary](../combinations/specialist-terraform-state-boundary.md) — Inspect planned changes without exposing or accidentally replacing persistent state.
- [Infrastructure change review](../combinations/specialist-terraform-change-review.md) — Determine whether a proposed infrastructure change has a documented recovery route.
- [Deployment target selection](../combinations/specialist-deployment-target-selection.md) — Identify the actual deployment destination and its access requirements.

**Adaptation.** Resolve the preset and read the techniques before choosing homepage versus supporting guide content. Start from the target's actual project type and reader task. Skip inapplicable practices; do not invent capabilities, branding, or evidence.

**Result to check.** A reader can select the relevant first action and interpret its actual outcome and limitations. Inspect the applicable target sources and perform the relevant authorized checks.

**Evidence.** Proposed strategy; no target execution.
