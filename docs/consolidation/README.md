# README HQ v0.0.7 consolidation

[Product version record](../../VERSION.json) identifies the intended product version and mandatory release gates; verified GitHub release, source tag and checksum establish actual publication. The original [archive index](../../versions/README.md) is unchanged and describes approved historical archives, not new product releases. No VIB sequencing or ledger is required. The historical v0.0.7 consolidation lane was `repair/v0.0.7-release-candidate`; its integration is preserved. Continue the owner's v0.0.7.x development series from main using the assigned branch and [version record](../../VERSION.json).

## Branch landscape

The [catalog](branches.json) classifies all 80 pre-consolidation branch heads: 6 Active, 15 Retired, 2 Legacy, 57 Historical. The original candidate was Active at consolidation and recorded separately. Labels retire superseded work lanes, not Git objects or unresolved criteria. No renames or deletes. The [draft PR disposition record](pull-requests.json) preserves all 12 review heads. Ten are ancestors of the full source; #163 is incorporated as review material; #152 is excluded as a separate-tool adoption proposal. No separate tool is merged into the product.

## Distribution

The [standalone review package](../../distribution/README.md) is the only candidate installation payload. Root source is the developer and archive workspace; do not copy it into adopters. Extract the package tree at an owner-authorized commit using `git archive APPROVED_SHA:distribution` into an empty directory; verify its inventory, then commit the files on a dedicated clean branch under the target's own instructions. Do not distribute review-only material. The package includes the unchanged reader, local guide, adopter-owned archive starter and exact-Git byte/inventory verifier, learning intake and optional portable Graphify kit. Inherited historical source-provenance verification remains source-only. The portable check verifies adopter-owned archive bytes and inventory, not owner or remote publication claims; review residual parity and adoption before publication.

## Rights and release

[Original licensing review](../licensing/README.md) is preserved at its historical scope. The [owner-approved scope and supplemental terms](../../distribution/NOTICE.md) are staged for authorized publication. The [original proposal](../../distribution/licensing/PROPOSED-SCOPE.md) remains historical; the full-package supplement identifies exact additional installation files and retains third-party rights and prior grants. No blanket license applies to excluded material. Do not publish before the version record's gates are satisfied. The owner-approved [release independence law](RELEASE-LAW.md) supersedes mandatory external-review completion and mandatory branch protection, not genuine defect acceptance. Direct acceptance replaces VIB mechanics, not substantive issue criteria. Preserve the original evidence branch and all public runner receipts; expiring artifacts are not automatically backed up.

Historical branch pins describe the consolidation observation, not a lock on future branch heads. Public verification checks that the pinned Git commit objects and reconciled ancestry remain available. Active product and companion branches may advance independently after review. The original 80-ref equality check is retained as point-in-time consolidation evidence, not a permanent release gate.

The [native publication procedure](PUBLICATION.md) describes owner dispatch, exact main qualification, checksum, public installation and collision recovery. The publisher was integrated into default main; actual authorized dispatch, release availability, and public package readback must still be verified.
