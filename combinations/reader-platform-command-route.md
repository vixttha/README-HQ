<!-- catalog
{
  "title": "Platform Command Route",
  "summary": "Run the correct command sequence for the actual shell and platform.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "reader-design",
    "experience"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "separate-platform-commands",
    "starting-directory-and-checkout",
    "copyable-quickstart",
    "prerequisite-or-installation-check"
  ]
}
-->

# Platform Command Route

**Reader task.** Run the correct command sequence for the actual shell and platform.

**Use when.** Run the correct command sequence for the actual shell and platform. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Separate platform commands](../techniques/separate-platform-commands.md) | Label POSIX and PowerShell paths where their commands differ. |
| [Starting directory and checkout](../techniques/starting-directory-and-checkout.md) | State where commands begin and which revision or project root they expect. |
| [Write a copyable Quickstart](../techniques/copyable-quickstart.md) | Give readers ordered commands they can paste into the supported shell. |
| [Prerequisite or installation check](../techniques/prerequisite-or-installation-check.md) | Show a fast way to check that the local environment is ready before the demo. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Run the correct command sequence for the actual shell and platform. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C18; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
