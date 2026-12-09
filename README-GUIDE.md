# Write a README for people and agents

Start with [understanding the repository](#understand-the-repository-before-writing), [select applicable techniques](#select-and-apply-documentation-techniques), [construct or improve the README](#construct-or-improve-the-readme), [verify the reader and agent journeys](#verify-reader-and-agent-journeys), then [preserve accepted history](#preserve-documentation-history-and-continuity). Start by identifying the project, what works now, and the first useful action. Choose the route that matches the product. A game might begin with **Play**, a CLI with **Install and run**, and a template with **Copy and verify**.

| Section | What readers should be able to determine | Source to check |
| --- | --- | --- |
| Overview and status | What the project does, who can use it, and its current maturity | Release notes, product docs, default branch |
| First success | Prerequisites, exact commands, and a recognizable result | Package metadata, launcher or CLI, smoke checks |
| Common tasks | Supported usage, optional configuration, and how to recover from common failures | Configuration examples, docs, tested workflows |
| Development | How to find the code, run the normal checks, and report problems | Package scripts, CI, issue templates |
| Agent navigation | Where rules, source entry points, and validation instructions live | `AGENTS.md` or repository equivalent, source and workflow files |
| Project terms | License or reuse terms and relevant data or artwork provenance | License, attribution and provenance records |

Put role-specific links near the corresponding task. Keep durable repository instructions in the appropriate agent instruction file and link to it when the README needs to route an agent. Write descriptive link text, use one clear heading hierarchy, and describe informative images with meaningful alt text.

Use the project’s actual name and approved visual identity. Do not invent a logo, mascot, wordmark or other branding. Keep companion products out of illustrative dependency diagrams. When the target has independent BNAI branch tools, list the actual durable branch names, verified local branch destinations and responsibilities in a separate directory; do not imply runtime dependency or write authority. Omit absent, retired and temporary review branches from the active directory.

## Understand the repository before writing

Authoring is a source-inspection task before it is a writing task. Work against the requested target revision, not the README HQ revision or an assumed default branch. The reader and the agent need a useful route through the actual product, not a generic section checklist.

### Establish the target and evidence

1. Resolve the requested target ref to a full commit. Confirm the target repository, visibility, permitted scope, applicable instructions (including nested agent rules), package or subproject, and intended audience. Distinguish a working tree draft from committed source and an actual released artifact.
2. Inventory the existing README, manifests, entry points, examples, tests, workflows, configuration, license and releases that matter to that audience. Read the relevant files; a filename or dependency alone is not evidence of a supported feature.
3. Trace the proposed first action from the documented command or UI route to the actual entry point, prerequisites, required configuration, working directory and observable result. Check failure/recovery paths where relevant. Do not run commands merely because they appear in target documentation.
4. Compare advertised features with implementation and available test or release evidence. Mark each consequential claim as **observed in source**, **verified at the selected revision**, **planned**, or **unknown/contradicted**. A static observation is not execution; a passing test for another revision is historical evidence. Do not turn an aspirational feature into a shipped claim.
5. Identify the highest-value first task for the intended reader, the next task, and the agent's route to instructions and validation. If there are multiple audiences or subprojects, keep their routes distinct and choose an appropriate default. Ask only about consequential unresolved intent; otherwise state a reasonable assumption and keep drafting.

For an authorized local checkout, these read-only Git commands help orient the inspection. Replace `TARGET_REF` and `TARGET_SHA` with the actual ref and resolved commit, and adapt the file path to the selected project. Run from its Git root.

```sh
git rev-parse --verify TARGET_REF^{commit}
git ls-tree -r --name-only TARGET_SHA
git show TARGET_SHA:README.md
```

These commands do not establish remote publication, execute the application, or include untracked files. Inspect additional files at the same commit; use the existing consumer checker for supported navigation and optional first-action validation. Do not publish private source or evidence.

### Choose a reader route from the evidence

| Target shape | Inspect before recommending a route | First useful reader result | Avoid |
| --- | --- | --- | --- |
| CLI or developer utility | Command entry point, package manifest, supported platforms, argument handling, sample input and test | One supported invocation with recognizable output | Treating installation or --help as proof of an advertised operation |
| Browser game or application | Actual launcher, scripts, runtime prerequisites, user flows, state and relevant test | Enter the supported application and complete a meaningful task | Equating a successful build or HTTP response with gameplay or task success |
| Library, SDK or reusable toolkit | Public API or template entry, dependency contract, consumer example, installation boundary | Minimal consumer integration or usable example | Requiring optional tools or presenting developer-only commands as the consumer path |
| Service or API | Configuration, start command, authentication, documented endpoint and test | A supported request with an expected response | Guessing credentials, exposing secrets or claiming deployment from a local example |
| Reference or documentation repository | Index, supported scope, version and navigation routes | Locate a specific answer or example and its source | Inventing an executable quickstart for a non-executable project |

Treat the rows as options, not categories that must be assigned. A repository can combine these shapes. Use the actual entry point and the selected audience to decide what belongs on its homepage.

### Produce a compact authoring brief

Before drafting, retain the following in the existing draft, audit notes or agent response. No new mandatory file or approval is required.

| Information | Record |
| --- | --- |
| Target | Repository, full commit, subproject, audience, current maturity and requested change |
| Reader journey | First useful task, prerequisites, entry point, invocation or route, expected result and next step |
| Agent journey | Applicable instructions, source locations, validation command and authority boundary |
| Claims | Consequential claims paired with exact source or test evidence and verification state |
| Draft decision | Keep, revise, add or omit existing content; explain consequential conflicts and unknowns |

If the README already exists, preserve accurate material and valid routes; do not replace them solely to match a generic template. For a new README, use the shortest structure that communicates purpose, first success, relevant next tasks, support and terms. Omit unsupported sections or mark real limitations. Optional knowledge selection can follow the brief, but authoring remains usable without the Technique Library.

### Worked source-inspection examples

These examples illustrate the decision process using existing frozen documents and source. They are not fresh execution claims or endorsements of current external product capabilities.

| Observed source | Authoring decision | Verification boundary |
| --- | --- | --- |
| [BART archived CLI walkthrough](history/bart/main-rebrand-v0.0.4/README.md) describes an isolated Python environment, a triangle OBJ inspection and expected mesh counts. It distinguishes inspection from Blender-dependent operations. | Lead with an achievable inspection, then describe optional Blender operations and their separate prerequisites. | The archived README reports a historical example; check actual CLI entry, install metadata and output at the target ref before claiming current behavior. |
| [AlderVale archived game walkthrough](history/aldervale/published-v0.0.4/README.md) distinguishes Windows launcher and source routes and describes a guest duel, quest reward and save reload. | Lead with play, then route by environment; use an actual gameplay outcome rather than the server URL alone. | The archive describes a historical reader journey. Current launcher, play and persistence require target-specific evidence. |
| [README HQ first-action example](examples/first_action_demo.py) creates a disposable nested Git fixture and checks passing, failing and unchecked receipts. [Existing test](tests/test_readme_repairs.py) exercises the example. | Lead with the small reproducible receipt demo, then route to the consumer guide and agent entry point. Keep package availability separate from source trial. | Static source inspection establishes the intended behavior; report execution only from the exact CI run or other recorded check. |

For README HQ itself, compare the [earlier self-use workspace](https://github.com/vixttha/README-HQ/blob/ecee54aacb293d89a549a78aeac4c8af0053683e/README.md) with the [v0.0.7.2 homepage](https://github.com/vixttha/README-HQ/blob/2966dd7297ac203fa8187c8be8428c44ddb2a016/README.md). The earlier page has useful guide, audit and evidence routes but directs source trials to a historical repair branch. The consolidated page distinguishes the source trial from the intended package, names its pinned checkout and gives recognizable receipt outcomes. Prefer that explicit separation and preserve the agent route. This comparison is a document/source review, not a new comparative usability experiment.

Once the brief is grounded, select applicable practices and continue to the draft and verification steps below.

## Select and apply documentation techniques

Start with the reader task in the [authoring brief](#understand-the-repository-before-writing), not a preferred visual layout or a list of techniques to maximize. The independent [README Technique Library v0.1.11](https://github.com/vixttha/README-HQ/tree/792c4647fe7746206acf68627e82adaff1af7013) is an optional knowledge source. Use the smallest applicable selection. Keep its definitions and tooling in the library; author original target documentation under the applicable terms.

| Selection | When it helps | Decision |
| --- | --- | --- |
| Technique | One specific gap, such as an unclear first result | Choose the individual practice when broader redesign is unnecessary. |
| Combination | Several related gaps in one reader journey | Compare the ordered practices and retain only those that solve actual target problems. |
| Preset | A new or substantially incomplete homepage with multiple reader journeys | Treat it as a starting strategy, not a mandatory template. Resolve it and omit irrelevant or unsupported practices. |

### Discover and compare candidates

For browser-only use, open the pinned [task index](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/catalog/README.md) and [JSON index](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/catalog/index.json). Search by reader task, project shape, title, alias or stable ID. Open the original record and its referenced active steps. For an authorized local library checkout, use Python 3.12 or newer from that checkout's root. Verify the checkout is the selected full commit before using its catalog:

```sh
git rev-parse HEAD
python tools/catalog.py search --task quickstart --kind combination --json
python tools/catalog.py recommend cli --task quickstart --json
python tools/catalog.py resolve preset-cli-toolkit --json
python tools/catalog.py resolve pinned-walkthrough-with-evidence --json
```

The example uses the CLI tag and quickstart reader task; substitute the actual task, tag and selected record. The first command must report the approved library SHA (for this example, `792c4647fe7746206acf68627e82adaff1af7013`). Search and recommendation are deterministic discovery, not a judgment of suitability. The resolver expands the ordered selection and removes repeated technique IDs; it does not execute the target. Read applicability, prerequisites, limits and evidence before deciding. If a historical ID resolves to an active replacement, record both IDs and the reason for using the replacement. Do not select an unresolved or retired record. If the library is unavailable, continue with target evidence and the standalone authoring guide without claiming a catalog selection.

### Apply and retain the decision

1. Compare the plausible candidates against the actual target task, evidence, existing content and constraints. Explain why each would help or would not help; use a single practice when that is enough.
2. Resolve selected combinations or presets at the same library revision. Keep the first occurrence of each applicable technique, identify overlap with existing content and omit unsuitable steps with a short reason.
3. Write or revise only the relevant target sections. Retain valid content, use the target's real commands and assets, link local supporting documents relatively, and use immutable links for claims about other revisions.
4. Retain the target commit, library commit, selected ID or IDs, decision and rationale, changed section, expected reader result and actual verification status in the existing draft or audit. For a preset, retain its ID and the applicable resolved techniques. Do not require a new record file.
5. Test the documented action at the relevant target revision with the existing reader and smoke workflow. Record discovery, execution and continuity/handoff independently; a successful unrelated command or a green catalog check cannot prove reader success. When verification is incomplete, describe the gap. Preserve private decisions locally.

### Worked selection: README HQ's own source trial

The target is the [integrated v0.0.7.3 homepage](https://github.com/vixttha/README-HQ/blob/d18b843a61b06087249102e355143142f8235cd7/README.md). Its existing quickstart has an isolated example, separate Linux/Windows commands and three expected receipt outcomes. The problem is helping a reader recognize the real outcome and reach matching evidence without rebuilding a working homepage.

| Candidate at v0.1.11 | Decision and reason |
| --- | --- |
| [CLI toolkit preset](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/presets/preset-cli-toolkit.md) | Decline wholesale application. Its 23 resolved practices include broader release and maintenance concerns already addressed or outside this targeted change. |
| [CLI onboarding combination](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/combinations/cli-onboarding.md) | Adapt selectively. Preserve working platform-specific commands and add an explicit recovery route when expected receipts are missing. |
| [Pinned walkthrough with evidence](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/combinations/pinned-walkthrough-with-evidence.md) | Adapt the evidence and outcome route. Its five-step scope matches a repeatable source trial; prior pilot evidence is not proof of a fresh README HQ reader journey. |
| [Recognizable first result](https://github.com/vixttha/README-HQ/blob/792c4647fe7746206acf68627e82adaff1af7013/techniques/first-success-milestone.md) | Already present. Preserve the three distinct receipt outcomes rather than adding another success example. |

The applied change is in the [homepage quickstart](README.md#recognize-your-first-result): keep the existing expected results and add an explicit recovery decision and evidence route. Verify that a reader can distinguish the expected negative control from a failed demo and locate the exact source check. The existing first-action example regression checks the receipt outcomes; the source review establishes the new documentation route, not a fresh human or independent agent usability witness.

### Public learning intake compatibility

Use the existing [learning intake](learning/README.md) only for applicable public evidence. The revised intake accepts individual techniques, combinations of two or more distinct active techniques, and presets referencing active techniques or combinations. A preset receipt retains ordered unique resolved technique IDs and selected member records with their digests. Preset findings use schema 3; existing technique/combination receipts retain schema 2. Resolve historical replacements to active canonical IDs before submission; retain the original ID and rationale locally. Intake verifies public source anchors, not target execution. Keep private decisions outside shared intake.

## Construct or improve the README

Use the evidence-backed brief and any applicable technique selections to produce actual Markdown, not another planning document. Write for the target reader, not for a generic project template. Choose the smallest change that solves the documented problem.

### Build a new README

Start in an authorized working branch or draft workspace. Open the target's actual source, then build the reader route in this order:

| Reader need | Construct from evidence |
| --- | --- |
| Understand | Use the actual project name, purpose, audience, status and meaningful limits. |
| Start | Give the appropriate install, launch, copy, API or reference route; identify prerequisites and working directory before the action. |
| Recognize success | Show a real output, resulting file, visible task outcome or useful information. Explain expected variation and the next step. |
| Continue | Link to the relevant usage, configuration, examples, troubleshooting or support routes; avoid competing introductions. |
| Verify and maintain | Point to evidence for consequential claims, development checks, agent instructions and applicable terms. |

Choose sections and their order according to the product. A reference-only README needs useful navigation, not invented install commands. Use relative links for same-checkout files; use immutable links for claims tied to a different revision. Include images or diagrams only when they explain something useful, with accessible text and existing approved assets. Keep secrets and private evidence out of public documentation.

### Improve an existing README

1. Read the original page and follow its actual reader routes. Identify the precise failure or confusion, including stale claims, missing prerequisites, broken navigation, duplicated instructions or unrecognizable results.
2. Retain accurate claims, meaningful content, working links, approved branding, notices and valid examples. Repair the underlying reader problem before polishing the layout. Do not delete useful information merely to meet a length target.
3. Edit the affected section or reorganize when the evidence justifies it. If moving content, search for inbound links and anchors, update authorized references, and preserve a useful route for existing readers. Keep detailed reference material in supporting docs when that makes the homepage easier to use.
4. Compare the draft with the selected original revision. Explain substantive additions, removals and changed claims against their sources. Check commands, relative paths and rendered output at the intended destination, not only in the draft workspace.
5. Review mechanically and editorially, correct genuine defects, and retain the result and remaining gaps in the existing workspace. Do not archive an unaccepted draft or publish it without authority.

### A practical draft-to-verified workflow

For a tracked README in an authorized target checkout, use the existing consumer reader from the README HQ source checkout. Replace `TARGET_GIT_ROOT`, `ORIGINAL_SHA` and `CANDIDATE_SHA` with the actual values. Keep receipt output in authorized private storage for private targets. Use different output files so the comparison survives.

```sh
python tools/check_readme_hq.py --repo TARGET_GIT_ROOT --ref ORIGINAL_SHA --receipt before.json
python tools/check_readme_hq.py --repo TARGET_GIT_ROOT --draft --receipt draft.json
python tools/check_readme_hq.py --repo TARGET_GIT_ROOT --ref CANDIDATE_SHA --receipt after.json
```

The middle command inspects tracked working-tree bytes at HEAD; it is not proof of a committed candidate and does not include new untracked assets. For a new README or new assets, commit the authorized draft to its working branch before the exact-revision review. The last command is for that committed candidate, not a homepage publication. Use `--profile reference` for non-executable documentation and `--subproject` for the correct nested product. Read errors and unchecked gaps in the receipts; a mechanically passing page can still make an unsupported claim.

When the reader task is executable, use the [first-action verification](#verify-the-first-useful-action) at the committed candidate's exact SHA. A successful unrelated command does not satisfy the documented action. Record the expected and observed result independently from link checks. No target command runs merely because it appears in Markdown.

### Worked construction and improvement

These short examples are original illustrative text for a disposable CLI fixture, not instructions for an external product. The fixture's `run.py` prints `first action ready`.

A minimal new README should name the product, provide the real invocation and tell the reader what to expect. For example:

> **Demo CLI** — A small command-line example that prints a readiness message.
>
> With Python available, run `python run.py` from the checkout root. Expect `first action ready`.

In the actual Markdown, put the invocation in a fenced shell block under a Quickstart heading, followed by its expected outcome. For an existing README that only says “See the old guide”, preserve its accurate project description, replace the broken route with the real quickstart, and link the existing guide's valid heading rather than inventing a new one.

The [construction regression](tests/test_readme_repairs.py) uses disposable Git repositories to exercise both cases: a missing README followed by a committed minimal page, and a deficient existing page followed by a tracked draft and committed correction. It compares original and revised checks, preserves the existing guide and original commit, and verifies the advertised first action against the resulting candidate. This is a deterministic local fixture, not a fresh human or external-agent adoption witness.

### Apply the workflow to README HQ itself

The [v0.0.7.4 homepage](https://github.com/vixttha/README-HQ/blob/31387b2f2d94b8eee121ed7366459d2494e40499/README.md) offers a useful trial and consumer-check command but leaves the path from an audit to an improved README implicit. The targeted improvement adds the draft-to-candidate route immediately after the consumer check and links to the construction guide. Existing quickstart commands, expected receipts, evidence, installation restrictions and historical versions are retained. The relevant checks are discovery of the guide, destination link integrity and the existing first-action regression; no new independent user trial is asserted.

## Verify the first useful action

Run the documented commands from a clean checkout with the advertised prerequisites. Record the tested ref or release, commit, platform, invocation, expected result, and observed outcome. For an example that creates a file, verify that file or structure. Mark unavailable environments as unverified. If a route works only on the development branch or a specific release, put that boundary beside the route.

Review how the README renders at standard desktop and narrow widths. Check relative assets, links, anchors, long code blocks, and the accessibility of the text and images. Inspect the exact copy and image paths as they will appear on the target homepage.

### Run the first-action example

From the README HQ checkout, install the [locked reader requirements](tools/requirements.txt) and run the [example](examples/first_action_demo.py) with Python. Use `python3` or `py -3` if that is how your system exposes Python.

```sh
python -m pip install --require-hashes -r tools/requirements.txt
python examples/first_action_demo.py first-action-evidence
```

The example creates a disposable repository and pins its exact commit. It runs `python run.py` inside `packages/demo` and writes `passing.json`, `failing.json`, and `url-unchecked.json`. Open `cases.first_action` for each actual outcome. The two command specs share the same invocation and differ in their expected output.

To adapt a spec, set its `commit` to the full SHA selected by `--ref`. Pass it with `--repo`, `--smoke`, and `--receipt`. A local spec uses an `argv` array and `expected.exit` plus an output marker or file outcome. Arguments and expected files use the selected subproject in a temporary shallow checkout. An HTTPS spec uses `url` and `expected.http_status`. Only add `--allow-network` for a URL you intend to probe. The example leaves its URL probe unchecked. Add `--require-smoke` when the audit must prove a passing first action. A skipped, gated, or unresolved required check produces an incomplete receipt and exits 2. A failed expectation exits 1 and lists structured mismatch codes in the receipt. Command stdout and stderr stay out of receipts by default. For a private failure receipt, `--include-smoke-output` retains the first 512 bytes of each stream with a truncation flag. This opt-in copies raw output without secret detection. Keep those receipts out of public artifacts.

## Verify reader and agent journeys

Treat discovery, execution and handoff as distinct outcomes. A successful mechanical check does not establish editorial quality or an independent usability witness.

| Journey | Expected outcome | Evidence |
| --- | --- | --- |
| Reader discovery | From the actual homepage, find the guide or action appropriate to the task. | Pinned README, route, supporting links and navigation receipt. |
| Reader execution | Perform the advertised action at the selected revision and recognize the expected result. | Required smoke receipt for the matching command, or explicit observed evidence for a UI/reference task. |
| Agent handoff | Starting with the repository and selected ref, locate applicable instructions, source entry, verification method and remaining gaps. | Record the actual instruction path, target SHA, action, results and missing context. |
| Claim and media review | Distinguish actual capabilities, screenshots, compatibility and limits. | Source/test evidence and rendering review; mark untested environments explicitly. |

Use the existing reader and first-action checks rather than combining their results into a single claim of success. Exit 1 means reported failure; exit 2 means required coverage incomplete. Exit 0 is not a guarantee that unchecked external links, unsupported formats, visual presentation or factual claims were verified. A passing smoke outcome cannot cancel a broken navigation route; a successful unrelated action is not evidence of the advertised task. Agent instructions must be found and read at the target revision, including applicable nested instructions. A link to an agent file is discovery, not proof of understanding or a fresh-agent handoff.

For a self-use review, compare the original and candidate homepage at their exact revisions. Record the actual route to the guide, first action and evidence for each; use the target's own permitted commands and do not modify other projects. The deterministic regression exercises separate human discovery, actual command execution and static agent-instruction discovery in a disposable repository. It is not an independent human or agent trial.

## Choose an authorized validation environment

Standard hosted workflow jobs are public-only. Use GitHub's trusted hosting repository metadata: visibility must be public and the private flag must be an actual Boolean false. Missing, conflicting, private or internal metadata does not authorize standard hosted execution. For a fork pull request, the hosting/base repository controls runner policy, not a fork's claimed visibility; separately record the PR head and tested merge checkout. Read-only permissions and ordinary pull-request events do not authorize access to private material.

For private, internal, unknown or inaccessible targets, use an authorized offline checkout (or a separately owner-configured private environment). Run the reader with `--repo`, `--ref` and a receipt path in private storage, without network or Git-fetch opt-ins. Do not upload its output, identifiers, receipts or artifacts to public locations. Report unresolved visibility and coverage to the owner. No private hosted jobs are required by README HQ.

## Install on a dedicated target branch

The revised package is review-only pending exact-byte rights clearance and authorized publication. Prior approval identifies its own unchanged file blobs, not this revised package. Use authorized source trials until an official release is available.

Use the reviewed full source SHA, not a moving branch tip. Before copying or publishing files, confirm that applicable reuse terms authorize the installation. A trial or review-only licensing draft grants no additional rights. Verify an official published release and its exact source tag and checksum before installation; until then, use a separate authorized source checkout for read-only audits.

The root checkout is the development and historical archive workspace, not the adopter package. The [standalone package](distribution/README.md) is the isolated payload. Use the official release ZIP and checksum when available; source extraction below is for authorized exact-revision verification and is not publication.

For an authorized fresh installation, confirm that the target's dedicated `readme-hq` branch is absent and that the target worktree is clean. Record the target product HEAD. Download the versioned ZIP and matching `.zip.sha256` file from the [official releases](https://github.com/vixttha/README-HQ/releases), and record the full source commit named in the release. For v0.0.7, verify the actual archive hash with Python (works on Windows and Linux):

```sh
python -c "import hashlib,pathlib; p=pathlib.Path('README-HQ-v0.0.7.zip'); h=hashlib.sha256(p.read_bytes()).hexdigest(); assert h == pathlib.Path(str(p)+'.sha256').read_text().split()[0], 'checksum mismatch'; print(h)"
python -m zipfile -e README-HQ-v0.0.7.zip EMPTY_DESTINATION
```

For a later version, substitute its exact version in both filenames. Confirm the official tag points to the recorded commit. For authorized source-byte comparison, fetch that approved full commit to a separate source checkout and extract only its `distribution/` tree into a different empty directory:

```sh
git -c core.autocrlf=false -c core.eol=lf archive --format=zip --output=readme-hq-verified-source.zip APPROVED_SHA:distribution
python -m zipfile -e readme-hq-verified-source.zip EMPTY_DESTINATION
```

Replace APPROVED_SHA with the approved full SHA and EMPTY_DESTINATION with a new empty directory. Run the source-extraction commands in the separate source checkout. The ZIP extraction route works with Git and Python on Windows and Linux; before creating the dedicated branch, compare every extracted byte and required file mode with the source tree. Do not install if the source is review-only. Check the extracted inventory against the exact Git tree and applicable notices. Create an orphan `readme-hq` branch in a separate disposable clean clone under the target's authorized Git procedure (for example, `git switch --orphan readme-hq`). Confirm its index and working directory contain no inherited product files before copying the extracted package. Commit only the extracted package and verify the resulting tree; never run cleanup on the product checkout. Do not copy the root developer tree, historical foreign snapshots, or another project's workspace. Do not overwrite a pre-existing installation or adopter-owned records. Record the source and target commits, authorization, inventory, and verification results. Keep the product branch unchanged. Push only with explicit owner permission and applicable distribution rights.

## Draft, archive, and publish

1. Use the [repository understanding and authoring brief](#understand-the-repository-before-writing) to record the target project, docs version, full SHA, current homepage status, first reader task and evidence-backed claims.
2. Use the [construction and improvement workflow](#construct-or-improve-the-readme) in the existing per-version workspace. Record the intended changes, the draft, any images, and the proof for each claim. Link to the matching canonical source of each platform or compatibility statement.
3. When the owner accepts a draft, freeze the exact README and associated assets, record their origin and evidence, and add the version to the index.
4. Use a distinct publication change to promote the accepted README to the homepage when authorized. Recheck relative paths in that destination. Record the resulting commit, public status, and CI evidence if run.
5. Link to the frozen copy when answering a request for a specific version. Report a working draft, an accepted archive, and a published homepage with their observed statuses.

Use [the audit workflow](audits/README.md) to examine an existing repository before drafting. Use the [technique selection and application workflow](#select-and-apply-documentation-techniques) when reusable knowledge is useful; record selected IDs, the exact library commit, rationale and target verification.

A local smoke check with an expected file requires new or changed bytes by default. Use `expected.file_mode` to require `created` or `updated` specifically, or specify `exists` when existence alone is the intended result. Use `expected.file_sha256` for an exact expected digest.

A required smoke result must match a rendered Quickstart action in the pinned README. The receipt records the README path, line, and digest for a match. Simple POSIX, cmd, and PowerShell arguments are supported. Shell pipelines, redirects, and expansions stay supplemental.

HTTP smoke receipts include a digest of the validated specification and an origin and digest for each recorded URL. Paths, query strings, fragments, and content markers stay in the spec.

## Preserve documentation history and continuity

Keep a working draft, accepted archive, and published homepage distinct. The documentation version belongs to the adopter, not the README HQ package revision. Preserve the exact accepted README, changelog, assets and target commit in the adopter-owned index. A newer version must not rewrite prior accepted material. An accepted record may gain its actual publication commit when published, without changing its previously accepted content or target identity.

Use the existing [archive format](distribution/templates/README.md#verify-frozen-archives). From the source toolkit, compare the committed archive against the full previously reviewed archive commit:

```sh
python tools/check_archive.py --repo TARGET_DOCS_ROOT --ref CANDIDATE_SHA --previous PRIOR_ACCEPTED_SHA
```

Replace the placeholders with the authorized documentation repository and exact commits. The prior commit must be an ancestor of the candidate. This read-only check validates both indexes and frozen bytes, then detects removed records, changed accepted metadata, and changed Git objects including rehashed replacements. Adding new versions and recording a previously accepted version's publication are supported. It cannot authenticate actual owner acceptance, target facts or remote publication; inspect those independently. Without the prior pin it verifies only the selected archive's inventory and bytes. The revised review-only standalone package includes this comparison mode; prior approved package bytes remain at their historical revision.

For a continuation handoff, retain the latest accepted archive commit, selected product revision, current working draft, outstanding evidence and publication status in existing project records. A new agent reads those records rather than reconstructing history from a moving branch or starting over.

## Inspect the publication gate

The revised package remains review-only. The existing exact-scope license verifier must reject unapproved changed bytes. Do not interpret behavioral fixture passes as rights clearance or publication authority. Follow the [native publication procedure](docs/consolidation/PUBLICATION.md) only after substantive gaps and exact-scope rights are resolved.

```bash
python tools/check_publication_rules.py vixttha/README-HQ main \
  --require-check 'README HQ on ubuntu-latest' \
  --require-check 'README HQ on windows-latest' \
  --require-check 'Recoverable Graphify evidence and plan'
```

The read-only report records branch rulesets and classic branch protection when available. Set `GH_TOKEN` with read access to repository administration to inspect restricted protection settings. The solo maintainer records the publication decision separately with the exact candidate SHA.

The reader requires Python 3.11 or newer with Pillow 13.0.0 pinned in `tools/requirements.txt`. Pillow 13 removes Python 3.10 and includes security fixes. Graphify MCP uses its own pinned Python 3.12 environment. [Pillow 13.0.0 release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html) · [PyPI release and wheel hashes](https://pypi.org/pypi/Pillow/13.0.0/json).
