# Write a README for people and agents

Start by identifying the project, what works now, and the first useful action. Choose the route that matches the product. A game might begin with **Play**, a CLI with **Install and run**, and a template with **Copy and verify**.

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

Once the brief is grounded, continue to the draft and verification steps below.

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

## Choose an authorized validation environment

Standard hosted workflow jobs are public-only. Use GitHub's trusted hosting repository metadata: visibility must be public and the private flag must be an actual Boolean false. Missing, conflicting, private or internal metadata does not authorize standard hosted execution. For a fork pull request, the hosting/base repository controls runner policy, not a fork's claimed visibility; separately record the PR head and tested merge checkout. Read-only permissions and ordinary pull-request events do not authorize access to private material.

For private, internal, unknown or inaccessible targets, use an authorized offline checkout (or a separately owner-configured private environment). Run the reader with `--repo`, `--ref` and a receipt path in private storage, without network or Git-fetch opt-ins. Do not upload its output, identifiers, receipts or artifacts to public locations. Report unresolved visibility and coverage to the owner. No private hosted jobs are required by README HQ.

## Install on a dedicated target branch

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
2. Work in a per-version workspace. Record the intended changes, the draft, any images, and the proof for each claim. Link to the matching canonical source of each platform or compatibility statement.
3. When the owner accepts a draft, freeze the exact README and associated assets, record their origin and evidence, and add the version to the index.
4. Use a distinct publication change to promote the accepted README to the homepage when authorized. Recheck relative paths in that destination. Record the resulting commit, public status, and CI evidence if run.
5. Link to the frozen copy when answering a request for a specific version. Report a working draft, an accepted archive, and a published homepage with their observed statuses.

Use [the audit workflow](audits/README.md) to examine an existing repository before drafting. Browse the [README Technique Library](https://github.com/vixttha/README-HQ/tree/README-Technique-Library) for techniques and combinations; record selected IDs, the exact library commit, owner rationale and target verification.

A local smoke check with an expected file requires new or changed bytes by default. Use `expected.file_mode` to require `created` or `updated` specifically, or specify `exists` when existence alone is the intended result. Use `expected.file_sha256` for an exact expected digest.

A required smoke result must match a rendered Quickstart action in the pinned README. The receipt records the README path, line, and digest for a match. Simple POSIX, cmd, and PowerShell arguments are supported. Shell pipelines, redirects, and expansions stay supplemental.

HTTP smoke receipts include a digest of the validated specification and an origin and digest for each recorded URL. Paths, query strings, fragments, and content markers stay in the spec.

## Inspect the publication gate

```bash
python tools/check_publication_rules.py vixttha/README-HQ main \
  --require-check 'README HQ on ubuntu-latest' \
  --require-check 'README HQ on windows-latest' \
  --require-check 'Recoverable Graphify evidence and plan'
```

The read-only report records branch rulesets and classic branch protection when available. Set `GH_TOKEN` with read access to repository administration to inspect restricted protection settings. The solo maintainer records the publication decision separately with the exact candidate SHA.

The reader requires Python 3.11 or newer with Pillow 13.0.0 pinned in `tools/requirements.txt`. Pillow 13 removes Python 3.10 and includes security fixes. Graphify MCP uses its own pinned Python 3.12 environment. [Pillow 13.0.0 release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html) · [PyPI release and wheel hashes](https://pypi.org/pypi/Pillow/13.0.0/json).
