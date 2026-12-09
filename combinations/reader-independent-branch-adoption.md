<!-- catalog
{
  "title": "Independent Branch Adoption",
  "summary": "Adopt a tool in its own branch while preserving target project state.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "reader-design",
    "adoption"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "copy-in-or-template-adoption-path",
    "clean-consumer-adoption-test",
    "describe-what-the-installer-changes",
    "save-or-persistence-checkpoint"
  ]
}
-->

# Independent Branch Adoption

**Reader task.** Adopt a tool in its own branch while preserving target project state.

**Use when.** Adopt a tool in its own branch while preserving target project state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Copy-in or template adoption path](../techniques/copy-in-or-template-adoption-path.md) | Identify what to copy, where it goes, and how to check the resulting project. |
| [Clean consumer adoption test](../techniques/clean-consumer-adoption-test.md) | Verify documented copy-in or install steps in a fresh consumer project. |
| [Describe what the installer changes](../techniques/describe-what-the-installer-changes.md) | Tell readers where binaries or files are installed, which persistent user settings change, and what supported option controls those changes. |
| [Save or persistence checkpoint](../techniques/save-or-persistence-checkpoint.md) | Tell readers what should survive a restart and how to confirm it. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Adopt a tool in its own branch while preserving target project state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C26; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
