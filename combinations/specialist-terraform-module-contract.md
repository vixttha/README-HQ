<!-- catalog
{
  "title": "Terraform module contract",
  "summary": "Interpret module inputs and outputs against the real contract.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-module-input-output-units",
    "link-the-machine-readable-interface-contract",
    "human-guide-for-a-structured-inventory",
    "declare-public-interface-boundary"
  ]
}
-->

# Terraform module contract

**Reader task.** Interpret module inputs and outputs against the real contract.

**Use when.** A terraform project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document module input and output units](../techniques/document-module-input-output-units.md) | Link generated variable and output references; give units, semantics and sensitive-value handling for nonobvious fields. |
| [Link the machine-readable interface contract](../techniques/link-the-machine-readable-interface-contract.md) | Point to the specification or schema for the interface addressed by the README and identify its version. |
| [Human guide for a structured inventory](../techniques/human-guide-for-a-structured-inventory.md) | Pair a machine-readable manifest with an explanation of its reader-facing purpose. |
| [Declare the public interface boundary](../techniques/declare-public-interface-boundary.md) | Identify which APIs carry compatibility commitments and which are internal. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Interpret module inputs and outputs against the real contract. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
