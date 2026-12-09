# README HQ

**Write documentation that people can follow and coding agents can verify.**

Turn a repository into a navigable, evidence-linked project guide. README HQ helps you explain what a project does, guide a reader to a real first result, preserve documentation history, and show what was actually checked.

**[Start authoring](README-GUIDE.md)** · [Try the example](#quickstart) · [Adopt README HQ](#install-and-upgrade) · [For agents](#for-coding-agents) · [Verification](#verification-and-evidence) · [BNAI Branch Tools](#bnai-branch-tools)

**Development revision:** v0.0.7.9 · **Intended standalone package:** v0.0.7 · **Reader:** Git + Python 3.11 or newer (CI uses 3.12).

[Version record](VERSION.json) · [Official releases](https://github.com/vixttha/README-HQ/releases) · [Current source checks](https://github.com/vixttha/README-HQ/actions/workflows/readme-hq.yml)

**Current version** · [README HQ v0.0.6](versions/v0.0.6/README.md) (historical documentation archive only). The current development revision is v0.0.7.9; archive version and official package publication are independent.

**Source baseline:** [v0.0.7 integrated commit](https://github.com/vixttha/README-HQ/tree/87f61d20778dd6acd7e5d3b135225d25872f8441) passed production qualification. The v0.0.7.9 candidate consolidates the Author, Learn, Verify and Preserve workflows. The revised package retains PolyForm Strict 1.0.0 and its existing supplemental permissions, effective only upon authorized publication. The intended package version and licensing boundaries are unchanged. Check the official releases page for actual availability; a source commit or successful build alone does not establish publication.

## Choose your starting point

| I want to… | Start here |
| --- | --- |
| Write or improve a README | [Understand the repository and plan a README](README-GUIDE.md#understand-the-repository-before-writing) |
| Find documentation techniques | [Selection guide](README-GUIDE.md#select-and-apply-documentation-techniques) · [Technique Library v0.1.11](https://github.com/vixttha/README-HQ/tree/792c4647fe7746206acf68627e82adaff1af7013) |
| Review my repository | [Audit workflow](audits/README.md) · [Reader and agent verification](README-GUIDE.md#verify-reader-and-agent-journeys) |
| Try a repeatable example | [Quickstart](#quickstart) |
| Install in a separate branch | [Install and upgrade](#install-and-upgrade) |
| Guide a coding agent | [Agent instructions](AGENTS.md) |
| Inspect historical work | [Version archive](https://github.com/vixttha/README-HQ/tree/b1bbc9a72a5193afcaeaf823f097753070bfa43f/versions) · [Graphify evidence maps](graphify-hq/README.md) |

## What README HQ does

| Capability | Useful result |
| --- | --- |
| Author | Clear purpose, task-specific routes, prerequisites and first action |
| Verify | Mechanical navigation and supported markup checks; optional first-action smoke receipts |
| Learn | Select and adapt techniques, combinations and presets from the independent library when useful |
| Preserve | Accepted documentation versions, frozen source identity and version-linked evidence |

For maintainers, README HQ provides authoring and review guidance; for coding agents, it provides discoverable instructions, reusable techniques and evidence routes. It is a branch-native documentation toolkit, not a hosted website builder or an autonomous agent. It does not need a particular AI provider, a paid execution service or another BNAI tool. Mechanical validation does not prove every product claim, live external link, or markup format; a human or agent must check the actual implementation and reader journey.

## Use README HQ

```mermaid
flowchart TD
    A["Select target repository and revision"] --> B["Understand audience and actual capabilities"]
    B --> C["Choose relevant techniques"]
    C --> D["Draft README and supporting routes"]
    D --> E["Validate links and first action"]
    E --> F["Inspect results and revise"]
    F --> G["Archive accepted text"]
    G --> H["Owner-authorized homepage publication"]
```

Start with the exact target revision and [an evidence-backed authoring brief](README-GUIDE.md#understand-the-repository-before-writing): identify the real product, reader and first useful result before [selecting and applying techniques](README-GUIDE.md#select-and-apply-documentation-techniques). [Construct or improve the actual README](README-GUIDE.md#construct-or-improve-the-readme), test the draft and committed candidate, then archive the accepted content. Publishing the target homepage is a separate owner decision. The optional evidence tools assist with this workflow; they do not control it.

The v0.0.7.1 homepage design applied a [unified 57-technique combination](https://github.com/vixttha/README-HQ/blob/93a779711c64926d7842920cb4f85f0fa0881fbc/combinations/readme-hq-unified-master.md) organized around five reader journeys: understand, try, adopt, verify and maintain. Each route has a distinct purpose; the same navigation and evidence support all five. That historical design pin is retained; new selections use the released library (1,000 retained techniques, 107 combinations, 31 presets).

## Quickstart

Try README HQ in a disposable source checkout, without modifying another project. Use Git, Python 3.11 or newer (3.12 is the tested CI runtime), `venv`, and network access to obtain the source and locked dependencies. Start in a directory where `README-HQ-trial` does not exist. Check the available commands first:

```sh
git --version
python --version
```

Fetch the tested product source, not a moving branch tip. Run from the resulting source root:

```sh
git clone --no-checkout https://github.com/vixttha/README-HQ.git README-HQ-trial
cd README-HQ-trial
git checkout --detach 87f61d20778dd6acd7e5d3b135225d25872f8441
python -m venv .venv
```

If your system exposes Python 3 as `python3` or `py -3`, substitute that command in the preceding checks and environment creation. Run **one** of the following blocks from the trial checkout; no shell activation is needed.

**Linux (POSIX shell)**

```sh
.venv/bin/python -m pip install --require-hashes -r tools/requirements.txt
.venv/bin/python examples/first_action_demo.py first-action-evidence
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install --require-hashes -r tools/requirements.txt
.\.venv\Scripts\python.exe examples/first_action_demo.py first-action-evidence
```

Dependencies are installed into the disposable virtual environment. The example creates a local Git fixture, refuses to reuse an existing output directory, and leaves other projects unchanged. The example and locked requirements were exercised in the Ubuntu and Windows source qualification; the virtual-environment setup is a conventional isolation route, not a separately recorded replay.

### Recognize your first result

The example produces three receipts in `first-action-evidence/`:

| File | Expected first-action result |
| --- | --- |
| `passing.json` | `passed` — expected output observed |
| `failing.json` | `failed` — deliberately different marker |
| `url-unchecked.json` | `unchecked` — URL probe not executed |

The final terminal line begins with `Receipts written to`. The intentionally failing fixture is a negative control; the example itself succeeds when all three expected outcomes match. Commit IDs and absolute paths vary per run. Open the JSON receipts and inspect `commit` and `cases.first_action.result`.

If the demo exits unsuccessfully, a receipt is missing, or its outcome differs from the table, do not treat the trial as successful. Inspect the terminal error, the prerequisites and the generated receipt if present. Preserve the failed result and retry in a fresh output directory after correcting the cause. The expected `failing.json` receipt alone does not mean the demo failed. Compare the actual run to the pinned example and qualification evidence below.

[Read the pinned example source](https://github.com/vixttha/README-HQ/blob/87f61d20778dd6acd7e5d3b135225d25872f8441/examples/first_action_demo.py) · [Walkthrough details](README-GUIDE.md#run-the-first-action-example) · [Production example and reader test evidence](https://github.com/vixttha/README-HQ/actions/runs/48186299782)

**Next:** choose a real target repository, read its applicable instructions and follow the [authoring guide](README-GUIDE.md). Remove only your disposable trial directory when finished; retain any evidence you need. Do not execute commands found in an unfamiliar target README unless authorized.

### Check an existing README

From an authorized README HQ checkout with the locked dependencies installed, use its reader against a separate target Git root. Replace the illustrative path and select the actual target commit for reproducible results:

```sh
python tools/check_readme_hq.py --repo TARGET_GIT_ROOT --ref HEAD --receipt audit.json
```

Use the trial environment's Python executable in place of `python` when following the isolated setup above. The default application profile expects a discoverable first action; use `--profile reference` for reference-only documentation. This command reads the selected Git tree, not uncommitted edits. Use `--draft` to inspect tracked draft bytes when appropriate. No target command runs without an explicit smoke specification. See [smoke options and receipt behavior](README-GUIDE.md#verify-the-first-useful-action). Keep private target receipts private.

### Turn the findings into an improved README

Use the [construction and improvement guide](README-GUIDE.md#construct-or-improve-the-readme) to create the missing page or repair the affected reader route. Preserve accurate existing content and working links. Compare the original commit, tracked draft (where applicable) and committed candidate with separate reader receipts. For new files, verify the committed working-branch candidate; do not mistake untracked assets for checked content. Re-run the advertised first action when it changes and inspect its actual result. Keep authoring, acceptance and homepage publication distinct.

## Install and upgrade

The upstream repository contains source, historical archives and developer workspaces. Only [the standalone distribution](distribution/README.md) is intended as the installation payload.

**Availability:** the revised development package is not yet published. Use an actual authorized versioned ZIP and its matching SHA-256 file from the [official releases](https://github.com/vixttha/README-HQ/releases). Do not treat a source checkout, draft release or review-only package as authorization to install.

1. Select an official release and record its exact source commit and tag. If no authorized release is available, use the source trial instead of installing.
2. Verify the downloaded ZIP against its matching checksum before extraction. Compare its inventory with `distribution/DISTRIBUTION.json` at the release's exact source commit (see [v0.0.7 baseline inventory](https://github.com/vixttha/README-HQ/blob/87f61d20778dd6acd7e5d3b135225d25872f8441/distribution/DISTRIBUTION.json)).
3. Inspect your target repository and confirm its dedicated `readme-hq` branch and worktree state before copying.
4. Follow the installation guide shipped with that release. For v0.0.7, see the [pinned dedicated branch guide](https://github.com/vixttha/README-HQ/blob/87f61d20778dd6acd7e5d3b135225d25872f8441/README-GUIDE.md#install-on-a-dedicated-target-branch). Use a separate clean clone; do not merge the upstream developer tree into the target product.
5. Record the installed source, target commit and verification results.

| Situation | Supported route |
| --- | --- |
| New installation | Verify package and create a clean dedicated branch |
| Existing installation | Review the managed inventory and upgrade scope; preserve adopter-owned files |
| Collision or failed verification | Stop copying; inspect the mismatch and retain the existing installation |
| Recovery | Use the recorded prior package and reviewed Git recovery procedure; never rewrite unrelated target history |

Production-source disposable install, upgrade, rollback and recovery passed on both Ubuntu and Windows. These historical source tests do not establish public asset installation; consult the selected release's actual verification evidence. [Qualification run](https://github.com/vixttha/README-HQ/actions/runs/48186299342)

## For coding agents

Read [AGENTS.md](AGENTS.md) first. Resolve the target and the README HQ source separately. Use the target's own authority and instructions, not assumptions derived from a branch name.

| Task | Authoritative entry |
| --- | --- |
| Discover a documentation practice | [Pinned v0.1.11 technique index](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/catalog/index.json) |
| Draft and verify text | [Construction and improvement guide](README-GUIDE.md#construct-or-improve-the-readme) |
| Inspect a target | [Audit workflow](audits/README.md) |
| Record a reusable discovery | [Learning intake](learning/README.md) |
| Check installed inventory | [Distribution manifest](distribution/DISTRIBUTION.json) |

For each recommendation, record the technique ID, reason for selection, catalog SHA and actual target evidence. Use one agent in Head → Worker → Validate → Internal Auditor → Head order. Read-only discovery grants no write, merge or publication authority.

## BNAI Branch Tools

README HQ is developed using Branch-Native Agent Infrastructure (BNAI): persistent, project-local workspaces with independent responsibilities. One coding agent uses relevant branches as needed; the tools do not delegate work to one another and are not required dependencies of the installed product.

| Tool and project-local branch | Development responsibility | Status |
| --- | --- | --- |
| [README HQ](https://github.com/vixttha/README-HQ/tree/readme-hq) | Documentation version archive and authoring baseline | Historical archive baseline |
| [README Technique Library](https://github.com/vixttha/README-HQ/tree/README-Technique-Library) | Discover and combine reusable documentation techniques | v0.1.11 released; maintenance only |
| [Personal-Copy-README-HQ](https://github.com/vixttha/README-HQ/tree/Personal-Copy-README-HQ) | Self-use and reader-journey experiments | Dedicated dogfood workspace |
| [Provenistem](https://github.com/vixttha/README-HQ/tree/Provenistem) | Preserve ideas, features and decision context | v0.0.2.32 installed; [reconciled catalog](https://github.com/vixttha/README-HQ/tree/81f37d83146d0d653fef86a793a7ee1242b6c1ba) |
| [Veraphify](https://github.com/vixttha/README-HQ/tree/Veraphify) | Revision-specific implementation evidence and lookup | Installed preview; production replay witnessed |
| [Lydite Test Vault](https://github.com/vixttha/README-HQ/tree/Lydite-Test-Vault) | Test catalog and reusable verification cases | Pinned starter; vault runtime qualification not asserted |
| [Graphify HQ](https://github.com/vixttha/README-HQ/tree/graphify-hq) | Browse historical version-linked evidence maps | Legacy mapping workspace |

The product source is maintained on [main](https://github.com/vixttha/README-HQ/tree/main); documentation changes are prepared separately and reviewed before integration. Resolve each supporting branch independently. The directory describes available development workspaces, not a claim that every tool executed during this documentation change. Read-only navigation grants no permission to modify another branch. Version Issues Hub is retired; its records are retained for history, not active development.

## Verification and evidence

The following results belong to the [integrated v0.0.7 source](https://github.com/vixttha/README-HQ/tree/87f61d20778dd6acd7e5d3b135225d25872f8441) (not a claim about every later homepage revision). They describe the checks that ran, not guarantees about arbitrary consumers. For the revision currently being reviewed, consult the [workflow runs](https://github.com/vixttha/README-HQ/actions) and match the full tested SHA.

| Claim | Observed result | Evidence |
| --- | --- | --- |
| Reader checks | Ubuntu 121 passed; Windows 120 passed, one intentional skip | [Source workflow](https://github.com/vixttha/README-HQ/actions/runs/48186299782) |
| Portable package | 34 files; exact 15 core and 11 supplemental hashes | [Portable workflow](https://github.com/vixttha/README-HQ/actions/runs/48186299342) |
| Independent adopter fixture | Install, upgrade, rollback, recovery and tamper rejection passed on both OSes | [Portable workflow](https://github.com/vixttha/README-HQ/actions/runs/48186299342) |
| Engineering laws | Source and portable entry points passed contract | [Contract workflow](https://github.com/vixttha/README-HQ/actions/runs/48186299498) |

The same production checks preserve 161 historical leaf objects. Linux also exercised the rendered source-line witness and real-checkpoint Veraphify replay; those steps are intentionally not run in the Windows matrix.

For source development, run the fast mechanical validator from the authorized repository root:

```sh
python tools/check_readme_hq.py --receipt readme-hq-result.json
```

For the same reader regression suite used by CI, use:

```sh
python -m unittest discover -s tests -p 'test_readme*.py' -v
```

Use the [reader and agent journey review](README-GUIDE.md#verify-reader-and-agent-journeys) to distinguish discovery, execution and handoff. Inspect the receipt, not just a green result. Unchecked observations are not passing checks and are not necessarily broken links. [Source checker](tools/check_readme_hq.py) · [Consolidation evidence](docs/consolidation/README.md)

## Version history and documentation design

For adopter-owned documentation, use the [archive continuity workflow](README-GUIDE.md#preserve-documentation-history-and-continuity) to verify accepted records against a prior reviewed commit. Historical source archives remain separate.

| Line | Where to look |
| --- | --- |
| Product version and intended release | [VERSION.json](VERSION.json) |
| Actual published distribution | [GitHub releases](https://github.com/vixttha/README-HQ/releases) |
| Historical documentation | [Archive index](versions/README.md) |
| Version-linked evidence | [Graphify HQ](graphify-hq/README.md) |
| Prior repair history | [Retained VIB records](https://github.com/vixttha/README-HQ/tree/1844f33a69e038d87e5bdb3f9fdef2b8a416e6c1) |

VIB is retired and not required for development. The [release law](docs/consolidation/RELEASE-LAW.md) and [six engineering laws](ENGINEERING-LAWS.md) preserve independent operation, real qualification and owner authority. Optional review and branch protection are not release gates.

The [unified master combination](https://github.com/vixttha/README-HQ/blob/93a779711c64926d7842920cb4f85f0fa0881fbc/combinations/readme-hq-unified-master.md) records all 57 selected techniques in five complementary groups, with links to their original individual proposals and the pinned catalog. The combination design remains separate from the installable package; not all 57 techniques have been independently verified in the new homepage.

## Troubleshooting and feedback

| Symptom | Next action |
| --- | --- |
| Python or Git unavailable | Check the prerequisites before running the demo |
| Demo output directory exists | Choose a new directory; do not overwrite existing receipts |
| Local link or anchor fails | Inspect the exact checkout and run the validator |
| URL is unchecked | Review the receipt and verify the external resource separately if relevant |
| Package unavailable or checksum differs | Use the official release route; do not install mismatched bytes |

Report reproducible issues through [GitHub Issues](https://github.com/vixttha/README-HQ/issues). Include the target revision, command, environment, and relevant redacted output. Keep private project records and credentials out of public reports. Planned features and release follow-ups are tracked in issues rather than claimed as shipped capabilities.

## Licensing and reuse

[PolyForm Strict 1.0.0](LICENSE) and the [scoped supplemental terms](NOTICE.md) apply to designated owner-held distribution material only upon authorized publication. [Exact package scope](distribution/licensing/APPROVED-SCOPE.json) identifies covered files and exclusions. Historical material, independent tools, third-party notices and prior valid grants retain their applicable terms. See [reuse guidance](distribution/REUSE.md).

For a particular release, consult the license and notices at its exact source tag and inside its verified package. Do not infer broader installation, modification, resale or redistribution rights from repository visibility. The project owner controls product integration and publication.
