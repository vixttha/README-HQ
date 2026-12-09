# README HQ agent entry point

Read [VERSION.json](VERSION.json) first; it distinguishes the current v0.0.7.x development revision, intended standalone package version, historical archive and homepage design provenance. For integrated product source, resolve `main` in `vixttha/README-HQ`; for assigned development work, resolve the explicitly selected working branch or PR. Do not select a retired release-candidate branch merely because it was once active. Use direct GitHub issues, one BNAI agent (Head → Worker → Validate → Internal Auditor → Head), and exact-revision public-runner evidence. VIB is retired and not required. Resolve the branch to a full commit and confirm it against reviewed evidence before using the adopter CLI and learning intake. Use `readme-hq` to look up historical archived versions; use VERSION.json for the development revision and intended package version, and verified GitHub release metadata, tag and checksum for actual publication status. For product development, consult the optional project-local [Provenistem idea and feature catalog](https://github.com/vixttha/README-HQ/tree/Provenistem) (v0.0.2.32 at consolidation). Preserve record identities and distinguish implementation evidence from release membership. Resolve the target repository's ref independently. Read the target's applicable instructions, version metadata, and repository rules at the selected ref.

| Request | Work |
| --- | --- |
| Show the versions | Read [the version index](versions/README.md). Return the requested project's HQ and homepage versions with status and pinned links. |
| Inspect a repository | Follow [the audit workflow](audits/README.md). Give ranked findings with source and validation status, then record a reusable discovery with source evidence; external catalog changes require separate review. |
| Draft or update a README | Start with [repository understanding and the authoring brief](README-GUIDE.md#understand-the-repository-before-writing). Inspect the target's actual entry points and audience, distinguish source observations from tested claims, then use the [construction and improvement workflow](README-GUIDE.md#construct-or-improve-the-readme) to produce the actual Markdown on a working branch, compare it with the original and [verify reader and agent journeys](README-GUIDE.md#verify-reader-and-agent-journeys) independently. |
| Archive or publish a README | Use the [history and continuity workflow](README-GUIDE.md#preserve-documentation-history-and-continuity) and the target repository's acceptance rules. Return the approved archive and homepage publication evidence independently. |

When selecting reusable knowledge, consult the independent [README Technique Library v0.1.11](https://github.com/vixttha/README-HQ/tree/792c4647fe7746206acf68627e82adaff1af7013) or a later authorized released revision. Use the [selection and application workflow](README-GUIDE.md#select-and-apply-documentation-techniques) to compare techniques, combinations and presets. Record applicability, exact catalog SHA, original and resolved IDs where relevant, decisions and target outcomes. Do not automatically apply every step of a preset. Keep project-specific recommendations in the audit. The library is in maintenance mode; report genuine catalog defects for separate authorized maintenance rather than expanding its records during normal README HQ work. If the library is unavailable, continue using the standalone guide and target evidence; do not claim a catalog selection.

Use the public branch for public-safe evidence and general techniques. Keep private repository identities, original files, and private evidence with the owner. Verify changes with `python3 tools/check_readme_hq.py` and report what was actually tested. The owner decides homepage publication and releases.

## Owner-approved engineering ecosystem laws

Decision ENGINEERING-ECOSYSTEM-LAWS-001 (2026-11-24). Mission: Build a toolkit that gives compatible LLM agents a structured engineering environment, rather than building another AI model.

<!-- engineering-laws:start -->
1. **Independence:** Every tool must remain independently installable, usable, versioned and maintained.
2. **Composability:** Installing additional tools expands the agent's capabilities without creating mandatory dependencies.
3. **Portability:** No mandatory AI provider, model, agent harness or paid execution service.
4. **Persistence:** Project knowledge, decisions, progress and evidence survive the termination of an AI session.
5. **Verification:** Development claims must be supported by reproducible, revision-bound evidence.
6. **Owner authority:** The human retains control over scope, architectural decisions, integration and releases.
<!-- engineering-laws:end -->

Remain standalone. Other tools are optional; their absence must not block normal operation. Preserve project-local authority and evidence; never automatically install, merge, synchronize or write to another tool's branch. No mandatory seventh coordinator, paid service or AI provider. Existing product scope remains authoritative. Change these laws only by explicit owner approval.

## Owner-approved release law

Read [README-HQ-LAW-RELEASE-001](docs/consolidation/RELEASE-LAW.md) before planning or releasing a README HQ version. Native exact-revision qualification, genuine defect resolution, internal audit and owner authorization are mandatory; branch protection is optional and must not block release. CodeRabbit and other optional external review providers are advisory; their unavailability alone is not a blocker. Preflight permissions early; follow the [native publication procedure](docs/consolidation/PUBLICATION.md) after it is integrated and qualified. The law applies to README HQ itself, not adopter repositories. Preserve the six engineering laws and single-agent execution.

## Agent capability discovery — v1

<!-- agent-capability:v1
{"schema_version":1,"id":"readme-hq","branch":"readme-hq","entrypoint":"AGENTS.md","scope":"Documentation authoring and version history","required_ecosystem_tools":[],"authority":"owner","discovery":"read-only","versioning":"independent"}
-->

A compatible agent may enumerate the target repository's branch refs, resolve this branch to a commit, and read its entry point at that exact commit. Read-only discovery confers no execution, write, integration or release authority. If this branch or marker is absent, the tool is absent or legacy/unverified; continue independently. Check the target's own instructions and owner scope before any action. The marker describes a capability, not a required registry or package version.

Installation convention: human or agent selects a reviewed exact source SHA, checks the dedicated target branch and collisions, follows [this product's own installation guide](README.md#install-and-upgrade), and records source/target SHA and preserved product state. Never merge a template workspace wholesale into product source. Existing installations require explicit reviewed upgrades; preserve local records and prior receipts. Optional evidence links do not authorize writes. No mandatory coordinator or other ecosystem tool.
