<!-- catalog
{
  "title": "Verifiable Engineering Intelligence",
  "summary": "Tie engineering claims and publication to actual bounded verification.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "mega-combination",
    "evidence"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "map-each-claim-to-the-check-that-can-reproduce-it",
    "permanent-proof-links",
    "claim-scope-labels",
    "declared-versus-observed-evidence",
    "exact-revision-walkthrough",
    "snapshot-source-identity",
    "expected-output-contract",
    "offer-a-smoke-test-and-a-full-reproduction-separately",
    "combined-commit-proof",
    "publication-path-verification",
    "published-release-link",
    "artifact-verification-instructions",
    "show-how-to-verify-the-artifact-s-producer",
    "license-and-reuse-link",
    "link-the-machine-readable-interface-contract",
    "document-the-scripting-interface",
    "human-guide-for-a-structured-inventory",
    "consistent-terms",
    "turn-examples-into-regression-tests",
    "separate-diagnostic-capture-from-sharing",
    "security-reporting-route",
    "support-and-issue-route",
    "safe-configuration-example",
    "benchmark-method-and-scope",
    "show-a-benchmark-case-that-changes-the-takeaway",
    "known-limitations-and-workarounds",
    "rendered-review-at-two-widths",
    "check-keyboard-navigation-on-the-rendered-readme",
    "give-color-coded-information-a-text-label",
    "purpose-specific-image-alternatives",
    "verify-which-readme-appears-on-the-repository-homepage",
    "lightweight-link-verification",
    "relative-navigation",
    "section-deep-links"
  ]
}
-->

# Verifiable Engineering Intelligence

**Reader task.** Tie engineering claims and publication to actual bounded verification.

**Use when.** Tie engineering claims and publication to actual bounded verification. The target project has the relevant real capabilities or documentation needs.

**Component combinations (in order).**

- [Claim-to-Proof Map](reader-claim-to-proof-map.md)
- [Exact Revision Replay](reader-exact-revision-replay.md)
- [Merge and Publication Evidence](reader-merge-and-publication-evidence.md)
- [Download Integrity](reader-download-integrity.md)
- [Mechanical Interface Contract](reader-mechanical-interface-contract.md)
- [Test Coverage Without Inflation](reader-test-coverage-without-inflation.md)
- [Privacy-Aware Diagnostics](reader-privacy-aware-diagnostics.md)
- [Capacity Evidence](reader-capacity-evidence.md)
- [Rendered Accessibility](reader-rendered-accessibility.md)
- [Homepage Verification](reader-homepage-verification.md)

| Technique | Contribution |
| --- | --- |
| [Map each claim to the check that can reproduce it](../techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) | Pair the claim or reported result with its command, expected outcome, and the data it produces. |
| [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |
| [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [Offer a smoke test and a full reproduction separately](../techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. |
| [Combined-commit proof](../techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. |
| [Publication-path verification](../techniques/publication-path-verification.md) | Test links and assets from the path where the README will actually ship. |
| [Published release link](../techniques/published-release-link.md) | Give a direct path to the release named in the README and its release notes. |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Show how to verify the artifact’s producer](../techniques/show-how-to-verify-the-artifact-s-producer.md) | Where a release provides a signed attestation, show how to verify it against the expected repository or workflow. |
| [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |
| [Link the machine-readable interface contract](../techniques/link-the-machine-readable-interface-contract.md) | Point to the specification or schema for the interface addressed by the README and identify its version. |
| [Document the scripting interface](../techniques/document-the-scripting-interface.md) | Show where scripts can find structured output and which outcomes return which exit codes. |
| [Human guide for a structured inventory](../techniques/human-guide-for-a-structured-inventory.md) | Pair a machine-readable manifest with an explanation of its reader-facing purpose. |
| [Consistent terms](../techniques/consistent-terms.md) | Use the same names for actions and objects as the code, UI, and linked instructions. |
| [Turn examples into regression tests](../techniques/turn-examples-into-regression-tests.md) | Generate test cases from examples in the maintained documentation source so changing an example also changes what gets tested. |
| [Separate diagnostic capture from sharing](../techniques/separate-diagnostic-capture-from-sharing.md) | Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. |
| [Security reporting route](../techniques/security-reporting-route.md) | Link the project’s supported private disclosure process when applicable. |
| [Support and issue route](../techniques/support-and-issue-route.md) | Tell readers where to report a bug or ask for help and what evidence to include. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Benchmark method and scope](../techniques/benchmark-method-and-scope.md) | Describe the workload, environment, revision, and units beside a performance result. |
| [Show a benchmark case that changes the takeaway](../techniques/show-a-benchmark-case-that-changes-the-takeaway.md) | Beside a favorable result, include a reproducible workload or flag change that reduces the advantage or changes performance. |
| [Known limitations and workarounds](../techniques/known-limitations-and-workarounds.md) | State a known constraint and the currently supported path around it. |
| [Rendered review at two widths](../techniques/rendered-review-at-two-widths.md) | Check the landing page on wide and narrow layouts for overflow or unreadable content. |
| [Check keyboard navigation on the rendered README](../techniques/check-keyboard-navigation-on-the-rendered-readme.md) | Use the keyboard on the published view to reach the primary links and any collapsible controls. |
| [Give color-coded information a text label](../techniques/give-color-coded-information-a-text-label.md) | Label states, branches, or series in words when color conveys their meaning. |
| [Write image alternatives for their purpose](../techniques/purpose-specific-image-alternatives.md) | Give informative, decorative, functional, and complex visuals the text treatment their roles require. |
| [Verify which README appears on the repository homepage](../techniques/verify-which-readme-appears-on-the-repository-homepage.md) | When multiple eligible README files exist, check which one the host surfaces and publish the expected content there. |
| [Lightweight link verification](../techniques/lightweight-link-verification.md) | Check that critical relative targets and anchors resolve at the claimed revision. |
| [Relative navigation](../techniques/relative-navigation.md) | Link same-checkout guides and assets with paths relative to the Markdown file. |
| [Section deep links](../techniques/section-deep-links.md) | Send the reader to the relevant part of a guide and recheck anchors when headings change. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Tie engineering claims and publication to actual bounded verification. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Owner-supplied RepoTracelith mega design 4; union of ten linked small combinations with first occurrence retained. Composition proposal, not a verified reader outcome.
