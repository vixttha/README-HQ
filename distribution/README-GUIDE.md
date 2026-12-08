# Author and maintain a project README

Use this local guide with the pinned consumer reader. Start by reading the target's actual instructions, source, version information and existing documentation. Record its repository, ref and full commit. Choose one first useful task for the intended reader.

| Step | Review |
| --- | --- |
| Orient | Explain the project and its present maturity; distinguish released functionality from plans. |
| Start | Document prerequisites, working directory, exact command and recognizable outcome. |
| Navigate | Give humans and agents role-specific routes, descriptive links, headings and useful image alternatives. |
| Verify | Check links, media, documented commands and the actual evidence supporting claims. |
| Archive | Preserve the accepted draft, associated assets, version identity, source revision and validation evidence. |
| Publish | Promote only the owner-accepted draft, verify the destination and record the publication commit separately. |

Use the [Technique Library](https://github.com/vixttha/README-HQ/tree/README-Technique-Library) at a reviewed exact revision when selecting practices; record IDs and rationale. No external companion product is required for manual authoring or local consumer validation.

## First action

From the package root, with Git and Python 3.11 or newer:

```sh
python -m pip install --require-hashes -r tools/requirements.txt
python examples/first_action_demo.py first-action-evidence
```

Inspect the generated passing, failing and unchecked receipts. The example is disposable and does not execute target project code.

## Review a consumer

```sh
python tools/check_readme_hq.py --repo /path/to/project --ref HEAD --receipt audit.json
```

Replace the path with the authorized Git root and select the exact commit you intend to review. Use `--subproject` for a nested package and `--profile reference` for a reference-only README. Use `--draft` only for tracked working-tree files at HEAD. Exit 1 means a reported error; exit 2 means required validation is incomplete. Read the receipt for actual outcomes and unchecked observations, rather than treating exit 0 as full coverage.

A first-action spec is JSON with the full target `commit`, an `argv` array, and `expected` containing an exit code plus an output marker or file outcome. Run only reviewed commands with the caller's permissions; opt in to network probes explicitly. Use `--smoke` and `--require-smoke` where an actual successful first action is necessary. Do not expose private evidence or raw command output publicly. For the complete smoke specification, see the [pinned original guide](https://github.com/vixttha/README-HQ/blob/43e29074099742a2c73741176286a44ccdf861a1/README-GUIDE.md).

## Maintain adopter-owned history

Keep a separate adopter-owned README workspace. Use [the archive starter](templates/README.md) to distinguish working drafts, accepted archives and published homepages. Do not copy foreign records or merge the toolkit branch into product source. For adopter-owned frozen archives, follow the [archive verifier instructions](templates/README.md#verify-frozen-archives) to check the exact committed inventory and byte digests. Archive authoring remains manual; the verifier does not authenticate owner approval, remote publication or continuity against earlier accepted commits. The inherited historical provenance checks and rebuilding historical Graphify maps remain upstream-only.

Use the project’s actual name and approved visual identity. Do not invent a logo, mascot, wordmark or other branding. Keep companion products out of illustrative dependency diagrams. When the target has independent BNAI branch tools, list the actual durable branch names, verified local branch destinations and responsibilities in a separate directory; do not imply runtime dependency or write authority. Omit absent, retired and temporary review branches from the active directory.
