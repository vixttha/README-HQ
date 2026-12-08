# README HQ

**Write project documentation that people and coding agents can navigate, use, and verify.**

README HQ is a repository-native documentation authoring and verification toolkit. It helps you explain what a project does, guide readers to a first useful result, preserve README versions, and tie technical claims to evidence.

**Current version** · [README HQ v0.0.6](versions/v0.0.6/README.md) (historical archive baseline, not a GitHub Release)

**Development candidate:** v0.0.7 · [authoritative product version record](VERSION.json)

> **Development status:** The v0.0.7 consolidation preserves the v0.0.6 repair program through checkpoint v0.0.6.140 as historical development evidence. No standalone installable release or operative reuse grant is asserted. See the [consolidation record](docs/consolidation/README.md).

## Start here

**[Open the README authoring guide](README-GUIDE.md)** — identify your reader, select a first useful action, and check claims against the target repository. This guide is from the v0.0.7 review candidate, not a published package.

| I want to… | Go to |
| --- | --- |
| Improve a project README | [Authoring guide](README-GUIDE.md) |
| Find reusable documentation practices | [Technique Library](https://github.com/vixttha/README-HQ/tree/88feb6971d2f49c530535f09d0defb1e9e1808bf) |
| Review a repository | [Audit workflow](audits/README.md) |
| Browse versioned documents | [Version archive](https://github.com/vixttha/README-HQ/tree/b1bbc9a72a5193afcaeaf823f097753070bfa43f/versions) |
| Browse version-linked evidence maps | [Graphify HQ](graphify-hq/README.md) |
| Start an agent-assisted review | [Agent entry point](AGENTS.md) |

## What the toolkit does

| Capability | Purpose |
| --- | --- |
| README authoring | Choose useful reader routes, document prerequisites and first actions, and verify claims. |
| Documentation validation | Check supported markup navigation, links, media, and optional first-action smoke tests with receipts. |
| Version history | Keep drafts, accepted archives, publication records, and evidence distinguishable. |
| Technique discovery | Learn reusable practices from an independently versioned catalog. |
| Evidence maps | Browse version-linked Graphify evidence and its provenance. |

The development candidate implements these workflows with documented boundaries; it is not a promise of complete validation for every markup format, remote resource, or project type.

## Use README HQ

1. Select the target repository and record its exact commit.
2. Read its applicable instructions and actual implementation.
3. Choose techniques for the reader's goal from the pinned library.
4. Draft the README, verify its navigation and first useful action, then record the results.
5. Archive the accepted draft and publish it only after owner approval.

For mechanical validation, use Git and Python 3.11+ in an authorized reviewed source checkout, not an unapproved consumer installation. From the candidate root:

```sh
python -m pip install --require-hashes -r tools/requirements.txt
python examples/first_action_demo.py first-action-evidence
```

The [first-action example](README-GUIDE.md#run-the-first-action-example) creates a disposable Git repository and three receipts: passing, failing, and unchecked. Choose a new output directory. See the [previous exact-revision validation](https://github.com/vixttha/README-HQ/actions/runs/48150477138) and [dogfood smoke run](https://github.com/vixttha/README-HQ/actions/runs/48125178373) for bounded historical verification. The [standalone package review](distribution/README.md) is a candidate, not an approved distribution. For the source workspace's installation review procedure, see [the dedicated branch guide](README-GUIDE.md#install-on-a-dedicated-target-branch).

## BNAI branch tools

These are separate development workspaces, not mandatory README HQ runtime dependencies. Navigation is read-only and does not authorize writes, installation or integration.

| Workspace | Responsibility |
| --- | --- |
| [readme-hq](https://github.com/vixttha/README-HQ/tree/readme-hq) | Historical archive baseline and documentation history |
| [README Technique Library](https://github.com/vixttha/README-HQ/tree/README-Technique-Library) | Reusable documentation knowledge |
| [Personal-Copy-README-HQ](https://github.com/vixttha/README-HQ/tree/Personal-Copy-README-HQ) | README HQ's own documentation trial |
| [Provenistem](https://github.com/vixttha/README-HQ/tree/Provenistem) | Existing project ideas and features; legacy installation |
| [Veraphify](https://github.com/vixttha/README-HQ/tree/Veraphify) | Version evidence; pinned preview installation |
| [Lydite-Test-Vault](https://github.com/vixttha/README-HQ/tree/Lydite-Test-Vault) | Test catalog; pinned portable starter |

## Verification and development

Development uses direct GitHub issues and pull requests under the BNAI single-agent workflow. Version Issues Hub is retired; its [historical records](https://github.com/vixttha/README-HQ/tree/1844f33a69e038d87e5bdb3f9fdef2b8a416e6c1) are retained for reference only and are not a development dependency.

See the [consolidation record](docs/consolidation/README.md) for branch dispositions and draft PR reconciliation. Follow the [integration acceptance issue](https://github.com/vixttha/README-HQ/issues/156) and [current version record](VERSION.json) for outstanding checks. A passing mechanical check is not release approval. Report reproducible defects with the exact revision, command, environment, and redacted output in [GitHub Issues](https://github.com/vixttha/README-HQ/issues).

## Licensing and distribution

The owner approved [PolyForm Strict 1.0.0](LICENSE) and [scoped supplemental terms](NOTICE.md) for designated original README HQ material, effective only upon authorized publication. The [exact package scope](distribution/licensing/APPROVED-SCOPE.json) excludes independent and uncleared material. Historical materials retain their own rights and notices. Do not infer general installation or redistribution permission from this review or public repository visibility. See [reuse issue #24](https://github.com/vixttha/README-HQ/issues/24).

README HQ is designed to remain independent of any mandatory AI provider, paid execution service, or companion tool.

The [six owner-approved engineering laws](ENGINEERING-LAWS.md) govern product development and independent tool adoption.
