<!-- catalog
{
  "title": "Terraform provider selection",
  "summary": "Initialize a supported module without editing its internals.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "terraform",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-provider-source-and-version-constraints",
    "distinguish-root-and-child-module-configuration",
    "prerequisite-or-installation-check",
    "minimal-working-example"
  ]
}
-->

# Terraform provider selection

**Reader task.** Initialize a supported module without editing its internals.

**Use when.** A terraform project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document provider source and version constraints](../techniques/document-provider-source-and-version-constraints.md) | State provider source addresses, compatible constraints and how they relate to the consuming root module. |
| [Distinguish root and child module configuration](../techniques/distinguish-root-and-child-module-configuration.md) | Show where callers supply provider configuration and where module requirements live. |
| [Prerequisite or installation check](../techniques/prerequisite-or-installation-check.md) | Show a fast way to check that the local environment is ready before the demo. |
| [Minimal working example](../techniques/minimal-working-example.md) | Show the smallest realistic input and operation that demonstrate the capability. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Initialize a supported module without editing its internals. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
