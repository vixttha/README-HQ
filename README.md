# README Technique Library

A field guide to reusable README techniques. Find a technique for a reader task, see where it was observed or verified, compare combinations that solve a larger problem, and select adaptable presets for different project types.

## Version and scope

The canonical `README-Technique-Library` branch is the standalone library distribution. Development branches and pull-request previews are not published versions. No separate packaged release is required.

**Library version:** [v0.1.11](versions/v0.1.11.json) — 1,000 retained technique IDs (997 active, 3 retired), 107 combinations, 31 presets. [Version history](versions/README.md). This catalog is independently versioned from README HQ. Its knowledge records and search tools require no README HQ installation, AI provider, or other companion product.

Use the [project examples](examples/README.md) to see how to select and adapt practices. The examples are source inspections, not claims of execution in those other projects.

## v0.0.1 baseline

The [frozen 144-technique map](https://github.com/vixttha/README-HQ/blob/059f5fb4d1c0c738736f9050a016dc8e46b46178/TECHNIQUE-MAP.md) defines the v0.0.1 roster. The [version manifest](versions/v0.0.1.json) lists those 144 stable IDs and the original commit. The original 144 stable IDs remain available alongside new practices. The map links every technique in the expanded roster.

## Techniques, combinations and presets

A technique is one practice; a combination is an ordered set of techniques serving a reader task; a preset is a reusable project strategy referencing techniques and combinations. Presets do not execute commands or change a target project. Keep only applicable steps and validate the actual README.

```sh
python tools/catalog.py search --kind preset
python tools/catalog.py recommend cli --json
python tools/catalog.py resolve preset-cli-toolkit --json
```

Selection is deterministic and tag-based, not an AI inference. Resolve expands the selected record in order, retaining the first occurrence of each technique. A retired record with an explicit active replacement can be resolved by its historical ID. Active search for an exact retired title, ID or alias returns its canonical replacement, and the retired finder links directly to it. Active selections cannot depend on retired records, and presets cannot reference other presets.

## Portfolio intelligence design family

The [v0.1.1 expansion](versions/v0.1.1.json) preserves 50 four-technique combinations, five larger combinations and the [107-technique portfolio preset](presets/preset-portfolio-intelligence.md). Each larger combination links its ten source combinations and contains their ordered unique technique IDs. They are ordinary combination records; no new schema or runtime is needed. Other presets address offline dashboards, private state, synchronization and lifecycle intelligence.

```sh
python tools/catalog.py search --tag mega-combination --kind combination
python tools/catalog.py recommend portfolio --json
python tools/catalog.py resolve preset-portfolio-intelligence --json
```

The design is reusable guidance, not evidence that a specific project's product capabilities work.

## Specialist design families

The [v0.1.2 expansion](versions/v0.1.2.json) adds 35 individual practices, 35 reader-task combinations and 12 project presets across APIs, infrastructure modules, web and mobile apps, Kubernetes, containers, supply-chain evidence, CI, governance and model hosting. Browse by `--tag specialist` or search for a project type. These records are independent proposals with source leads, not imported records from the unavailable deep-research archive.

## Expanded research families

The [v0.1.3 candidate](versions/v0.1.3.json) adds 299 original, research-informed technique records in 30 subject families. Search `--tag research-expansion` or a subject tag such as `embedded`, `browser-testing`, or `internationalization`. Each record describes a use condition, practice, illustrative example, limits, and target-specific result to check. Source leads are not independently verified reader outcomes. The unavailable 840-record research archive is not imported or counted.

The [v0.1.4 candidate](versions/v0.1.4.json) adds 87 specialist practices across 20 research families. Search by `--tag expansion-v014`. Each new technique contains its own reader problem, original example and concrete target check; target effectiveness remains unverified.

The [v0.1.5 candidate](versions/v0.1.5.json) adds 69 further practices for network protocols, messaging, data storage and computational notebooks. Search by `--tag expansion-v015`. Source leads and original illustrative examples do not establish target execution.

The [v0.1.6 candidate](versions/v0.1.6.json) adds 74 further practices for Markdown, documentation publishing, packaging ecosystems, mobile and desktop delivery, and license metadata. Search by `--tag expansion-v016`. Source leads and illustrative examples do not establish target execution.

The [v0.1.7 candidate](versions/v0.1.7.json) adds 75 further practices for cloud systems, hardware, robotics, and development environments. Search by `--tag expansion-v017`. Source leads and illustrative examples do not establish target execution.

The [v0.1.8 candidate](versions/v0.1.8.json) adds 56 further practices for data contracts, testing, scientific pipelines and accessibility. Search by `--tag expansion-v018`. Source leads and illustrative examples do not establish target execution.

The [v0.1.9 candidate](versions/v0.1.9.json) adds 42 further practices for browser, frontend and integration behavior. Search by `--tag expansion-v019`. Source leads and illustrative examples do not establish target execution.

The [v0.1.10 candidate](versions/v0.1.10.json) adds 97 further practices for repository operations, release semantics, runtime configuration and data exchange, reaching 1,000 individual technique records. Search by `--tag expansion-v0110`. Source leads and illustrative examples do not establish target execution or full semantic uniqueness.

The [v0.1.11 maintenance release](versions/v0.1.11.json) freezes record growth, reconciles three duplicate identities, improves task and technology discovery, and adds replacement resolution. The bounded release establishes catalog functionality and integrity, not exhaustive source verification or semantic uniqueness. Individual knowledge improvements continue in future versions.

## Find and learn a technique

1. Start with a reader task or use-case phrase. Use the [JSON index](catalog/index.json), [task pages](catalog/README.md), or offline search below. The JSON index lists titles, IDs, aliases, tags, use cases, evidence status, and paths relative to this branch’s root.
2. Open the linked Markdown record. Read **Use when**, **Practice**, and **Example** to decide what applies to the project.
3. Use **Result to check** to verify the adaptation against the target project. Read **Evidence** for the limits of what the library establishes.

## Browse or search

- [Explore the full technique map](TECHNIQUE-MAP.md) for individual practices.
- [Browse by reader task](catalog/README.md) to see techniques, ordered combinations and presets. The JSON index distinguishes their `kind` values.
- [Find a title, alias, ID, or tag](catalog/search.md) using your browser’s Find command. Large lists show page links. [Retired records](catalog/retired.md) have their own finder.
- Search a checkout with Python 3.12 or newer. Add `--json` for structured output.

```sh
python tools/catalog.py search "proof links" --task verification
python tools/catalog.py search "backup restore test" --kind technique --limit 5 --json
python tools/catalog.py search --kind combination --tag quickstart --limit 25 --offset 25 --json
```

Search matches word prefixes (one- and two-character terms require exact words, and common synonyms are expanded without replacing an exact title, ID or alias) across titles, IDs, aliases, tags, summaries, and use cases, without regard to case or accents. All query words must match. Exact titles, IDs, and aliases rank first; equally relevant results prefer stronger evidence. Filter by task, kind, tag, evidence, or status. Search defaults to active records, and `--status all` includes retired entries.

## For coding agents

Resolve the library branch or approved version to a full commit and read the record at that revision. Start with the target's actual project type and reader task. Use `recommend` for candidate presets, `search` for more focused practices and `resolve` for ordered unique technique IDs. Read the selected records' practice, applicability, limits and evidence before adapting them. A matching tag is not proof of suitability, and an illustrative example is not a verified result. Record the selected library revision and IDs with the target's own documentation evidence. The library is read-only guidance; it does not grant execution, write, merge or release authority over another project.

## Maintain the catalog

Use the [research guide](RESEARCH.md) to gather evidence and the [record templates](TEMPLATES.md) to add or update an entry. Each technique, combination or preset has one Markdown record. The generated indexes list it under every relevant reader task.

Commit the record files and regenerated browser indexes together. GitHub Actions checks the committed indexes, rebuilds them for validation, and runs the regressions on pull requests and canonical-branch pushes. The workflow is read-only and does not push generated commits or publish a release. On a working branch or historical checkout, rebuild the indexes before relying on generated browser pages.

For a local preview, run `python tools/catalog.py build`. Run `python tools/catalog.py check` to detect invalid metadata, duplicate IDs or search names, missing or retired referenced records, and stale indexes.

## How to read the evidence

v0.1.11 retains 3 verified, 33 observed and 964 unverified technique records (including retired identities). Passing catalog regression tests does not verify individual practices. Read each record's evidence and validate applicability in the target README.

| Status | Meaning |
| --- | --- |
| Observed | The technique appears in a pinned source. Its effect on the reader task still needs a check. |
| Verified | A named check was run at a stated revision and, where relevant, environment. Read the record for the result and whether it passed. |
| Unverified | The research or check is incomplete. The record says what is missing. |

Use the scope and limitations in each record to judge whether it transfers to your project.

## Use independently

Browse the branch on GitHub or use an authorized checkout with Python 3.12 or newer. No third-party Python packages or README HQ runtime are needed for catalog search, resolution or validation. Pin a reviewed full commit for reproducible selection; run `python tools/catalog.py build` then `python tools/catalog.py check` in the checkout. The generated pages are derived from the record files. Search and resolution do not edit any target repo. See the [version record](versions/v0.1.11.json) for the release scope.

## License and independent README use

The owner-held original material in this standalone library is offered under [PolyForm Strict License 1.0.0](LICENSE) (`PolyForm-Strict-1.0.0`), including original tooling, tests, workflow and guidance, technique, combination and preset expression, and generated indexes to the extent the owner holds the applicable rights. The license text is unmodified. The terms apply prospectively to this licensed library revision and subsequent revisions carrying these terms, not to unrelated products or earlier grants.

**Separate permission from the owner:** Humans and agents may consult the catalog to learn its techniques, combinations and presets and apply the underlying practices and ideas to independently authored READMEs. They may use, modify and distribute those independently authored READMEs, including for commercial projects, under their own applicable terms. This permission does not authorize reproducing or redistributing the library or substantial portions of its protected expression, repackaging the catalog, or modifying or redistributing its tooling. It does not extend the PolyForm license to commercial operation of the library software; obtain separate permission for uses requiring rights not granted here.

Third-party material remains subject to its own applicable rights and notices. References to external sources do not grant rights in those sources. Prior valid licensing grants and rights available under applicable law are unaffected. Public repository visibility alone does not authorize redistribution.
