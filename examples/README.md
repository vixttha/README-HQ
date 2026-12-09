# Project adaptation examples

These are read-only, revision-pinned source inspections. They demonstrate how to choose and adapt a strategy, not that every proposed technique or external application ran. No external repository is modified.

| Project | Suggested strategy | Observed README practices | Adaptation limits |
| --- | --- | --- | --- |
| [README HQ](https://github.com/vixttha/README-HQ/blob/1f2bd364b698f9f144500a6be3dc937714105e41/README.md) | [Flagship](../presets/preset-flagship.md) | Separate product and homepage revisions; primary authoring link; receipt result states; dedicated BNAI directory | Official product publication is independent of homepage qualification. |
| [Code Stack](https://github.com/vixttha/Code-Stack/blob/4a94d861e99355f4bc6f809a4190a933b532c65b/README.md) | [BNAI native](../presets/preset-bnai-native.md) or [CLI toolkit](../presets/preset-cli-toolkit.md) | Diagram connects source, analysis and outputs; separate human and agent routes; documented CLI and expected output | Source inspection only; do not infer all advertised capabilities or execute the target. |
| [AlderVale](https://github.com/vixttha/AlderVale-Pact-of-Ten/blob/cfee36b190a53863e91f277e41382c330f7239a9/README.md) | [Game showcase](../presets/preset-game-showcase.md) | Windows launcher, source route, first quest and resume/save instructions | Real screenshots are target-owned; no new branding; game not executed in this review. |

## Try a selection

From the library root, run `python tools/catalog.py recommend cli --json` and `python tools/catalog.py resolve preset-cli-toolkit --json`. The first command selects active tagged presets, the second returns ordered unique technique records. Try `game` or `bnai` in the first command for the other project types. Read the actual technique records and adapt the applicable practices. Do not claim execution or copy target assets without permission.
