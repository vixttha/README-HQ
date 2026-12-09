# Repository audits

A README HQ audit is a source-based review of a repository's front door. It identifies missing information, stale claims, and useful techniques that may fit other projects. Use the [portfolio audit](2026-11-19-foundation.md) as the first example.

## Inspect a repository

1. Resolve the requested ref to a full SHA. Note repo visibility, branch purpose, applicable instructions, project maturity, and the latest advertised release. Check for alternate README files and docs branches before calling a README missing.
2. Read the complete homepage README. Follow its primary routes through the repo tree into actual manifests, commands, code entry points, docs, tests, workflows, releases, and license. Inspect source branches and version history when they affect a claim. Use the [repository understanding guide](../README-GUIDE.md#understand-the-repository-before-writing) to distinguish source observations, exact-revision verification, planned capabilities and unknown claims before recommending changes.
3. Walk the first task as a new human reader. Verify prerequisites, supported platform, command order, output, and next action. Verify headings, anchors, path and case accuracy, image alternatives, and rendering where possible.
4. Walk the first task as an agent using the [reader and agent verification guide](../README-GUIDE.md#verify-reader-and-agent-journeys). Verify where to find authoritative instructions, what version and SHA are in scope, which files are entry points, what command proves success, and which write or release actions the owner controls.
5. For findings, distinguish static inspection from a run at the selected ref. Record severity, reader impact, source file and lines or a commit link, verification status, and a specific fix. List untested routes and any access limits.
6. When reusable knowledge helps, use the [technique selection and application workflow](../README-GUIDE.md#select-and-apply-documentation-techniques). Compare individual techniques, combinations and presets at the pinned external catalog revision, inspect applicability and target evidence, and retain the decision and outcome locally. Do not expand the maintenance-only catalog during ordinary product work; report genuine catalog defects separately. A catalog match is not a verified reader result.

When authorized to implement a finding, follow the [construction and improvement workflow](../README-GUIDE.md#construct-or-improve-the-readme). Compare the original and candidate reader routes; preserve unaffected accurate content. An audit alone does not authorize target edits or publication.

## Audit record

Keep a dated Markdown record with the repo and ref, examined surfaces, top findings, first-action result, and open verification gaps. For adopted or proposed techniques, list the catalog ID, applicability, and next change. A scoped inspection leaves the target repo read-only unless edits are requested. Use only public-safe evidence in this public repository.
