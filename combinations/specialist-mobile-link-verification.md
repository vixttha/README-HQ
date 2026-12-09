<!-- catalog
{
  "title": "Mobile deep-link verification",
  "summary": "Check that the intended domain opens the intended test application.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "mobile",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-deep-link-domain-association",
    "exact-revision-walkthrough",
    "expected-output-contract",
    "claim-scope-labels"
  ]
}
-->

# Mobile deep-link verification

**Reader task.** Check that the intended domain opens the intended test application.

**Use when.** A mobile project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document deep-link domain association](../techniques/document-deep-link-domain-association.md) | Identify the domain association, relevant app identity, and a supported verification route. |
| [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Check that the intended domain opens the intended test application. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
