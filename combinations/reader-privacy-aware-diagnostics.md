<!-- catalog
{
  "title": "Privacy-Aware Diagnostics",
  "summary": "Help readers diagnose problems without disclosing private state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "reader-design",
    "evidence"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "separate-diagnostic-capture-from-sharing",
    "security-reporting-route",
    "support-and-issue-route",
    "safe-configuration-example"
  ]
}
-->

# Privacy-Aware Diagnostics

**Reader task.** Help readers diagnose problems without disclosing private state.

**Use when.** Help readers diagnose problems without disclosing private state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Separate diagnostic capture from sharing](../techniques/separate-diagnostic-capture-from-sharing.md) | Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. |
| [Security reporting route](../techniques/security-reporting-route.md) | Link the project’s supported private disclosure process when applicable. |
| [Support and issue route](../techniques/support-and-issue-route.md) | Tell readers where to report a bug or ask for help and what evidence to include. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Help readers diagnose problems without disclosing private state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C37; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
