<!-- catalog
{
  "title": "Homepage Verification",
  "summary": "Verify the actual homepage and its working navigation.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "reader-design",
    "evidence"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "verify-which-readme-appears-on-the-repository-homepage",
    "lightweight-link-verification",
    "relative-navigation",
    "section-deep-links"
  ]
}
-->

# Homepage Verification

**Reader task.** Verify the actual homepage and its working navigation.

**Use when.** Verify the actual homepage and its working navigation. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Verify which README appears on the repository homepage](../techniques/verify-which-readme-appears-on-the-repository-homepage.md) | When multiple eligible README files exist, check which one the host surfaces and publish the expected content there. |
| [Lightweight link verification](../techniques/lightweight-link-verification.md) | Check that critical relative targets and anchors resolve at the claimed revision. |
| [Relative navigation](../techniques/relative-navigation.md) | Link same-checkout guides and assets with paths relative to the Markdown file. |
| [Section deep links](../techniques/section-deep-links.md) | Send the reader to the relevant part of a guide and recheck anchors when headings change. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Verify the actual homepage and its working navigation. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C40; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
