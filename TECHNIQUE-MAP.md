# README technique map

This map groups individual techniques by the job they do for a reader or maintainer. Each linked technique has a learning record. This map links every historical and active technique record; retired duplicates are labeled. Source leads and illustrative examples are not execution evidence.

A technique belongs wherever its behavior helps. This map gives each one a primary home for browsing. The searchable catalog can list a single record under more than one task.

## Purpose and audience

Help readers decide whether they’re in the right place.

- [State the project’s purpose](techniques/project-purpose-statement.md) — Tell a new reader what the project does and what they can accomplish with it.
- [Audience and use cases](techniques/audience-and-use-cases.md) — Name the people and jobs the project serves.
- [Value proposition](techniques/value-proposition.md) — Explain the practical payoff or problem the project removes.
- [Project status and maturity](techniques/project-status-and-maturity.md) — Distinguish a preview, stable release, or archived project.
- [Explain how to choose an update channel](techniques/explain-how-to-choose-an-update-channel.md) — When multiple release streams are offered, state the differences in stability, update cadence, and what the reader should install. nginx labels mainline, stable, and legacy downloads.
- [Distinguish source from the shipped product](techniques/distinguish-source-from-the-shipped-product.md) — Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. VS Code does this for Code - OSS and Microsoft’s Visual Studio Code distribution.
- [Match model variants to their files and runtime](techniques/match-model-variants-to-files-and-runtime.md) — List the exact variants readers can obtain and show how the base or instruction-tuned version, weight format, and precision affect runtime compatibility and resource needs. Point to the matching model card and example for each supported option. For derived weights, link the base model and name the relationship. [Gemma variant and memory guide](https://gemma.ai/models/gemma-4/) · [Gemma GGUF model card](https://huggingface.co/google/gemma-3-12b-pt-qat-q4_0-gguf)
- [Capabilities at a glance](techniques/capabilities-at-a-glance.md) — Show the few important things readers can do today.
- [Scope boundaries](techniques/scope-boundaries.md) — Call out material limitations or environments outside the supported scope.
- [State what the dataset represents](techniques/state-what-the-dataset-represents.md) — Describe the unit of observation, collection period, geographic or population coverage, and material exclusions. Name the release the coverage applies to and distinguish sampled records from the population they represent by labeling each explicitly. [U.S. Census ACS microdata coverage](https://api.census.gov/data/2024/acs/acs5/pums.html) · [W3C DCAT coverage properties](https://www.w3.org/TR/vocab-dcat-3/)
- [List what each format can read, write, and preserve](techniques/list-what-each-format-can-read-write-and-preserve.md) — Separate input and output support. State which content or formatting a named conversion may lose, and how to check a result that needs fidelity. Pandoc distinguishes its readers and writers and explains lossy conversions.
- [Disclose telemetry defaults and controls](techniques/disclose-telemetry-defaults-and-controls.md) — Name the data a tool collects, the default participation state, and how to view or change the setting. Next.js documents the data collected and its opt-out control.
- [Alternatives and tradeoffs](techniques/alternatives-and-tradeoffs.md) — Explain when a related tool or approach fits a reader better.
- [Roadmap pointer](techniques/roadmap-pointer.md) — Link planned work to a maintained roadmap and distinguish it from available features.
- [Status badges](techniques/status-badges.md) — Surface meaningful build, release, or license signals and link each badge to its source.

[GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) · [Pinned BART introduction](https://github.com/vixttha/Blender-Agent-Refinement-Toolkit/blob/3e7f9e02e61739825b56bcafecebbd0221cc9657/README.md)

## Demos and visuals

Show what using the project looks like.

- [Live demo or playground](techniques/live-demo-or-playground.md) — Link directly to a usable experience and state access requirements.
- [Link both a notebook preview and a runnable notebook](techniques/link-both-a-notebook-preview-and-a-runnable-notebook.md) — Label the link for inspecting saved results and the link for launching the notebook at the corresponding revision. GitHub renders notebooks statically, while Binder can open a particular notebook for execution.
- [Screenshot or result preview](techniques/screenshot-or-result-preview.md) — Show the key product screen or output readers should recognize.
- [Annotated screenshot](techniques/annotated-screenshot.md) — Identify the controls or evidence a reader needs to notice.
- [Animated micro-demo](techniques/animated-micro-demo.md) — Show a short interaction sequence that needs no narration.
- [Captioned video walkthrough](techniques/captioned-video-walkthrough.md) — Demonstrate a longer workflow with captions or a transcript.
- [Minimal working example](techniques/minimal-working-example.md) — Show the smallest realistic input and operation that demonstrate the capability.
- [Architecture or flow diagram](techniques/architecture-or-flow-diagram.md) — Show component relationships or the order of steps.
- [Asset caption and provenance](techniques/asset-caption-and-provenance.md) — Name what a visual shows and identify its source or build where relevant.
- [Show how asset variants map to published files](techniques/show-how-asset-variants-map-to-published-files.md) — Give the file naming pattern, label the dimensions or styles that change the filename, and show where to check whether a combination exists. Fluent UI’s SVG README specifies the names and which file inventory determines availability.
- [Write image alternatives for their purpose](techniques/purpose-specific-image-alternatives.md) — Give informative, decorative, functional, and complex visuals the text treatment their roles require.
- [Theme-aware images](techniques/theme-aware-images.md) — Check readability against light and dark backgrounds and provide variants when needed.
- [Text equivalent for a chart or diagram](techniques/text-equivalent-for-a-chart-or-diagram.md) — Put essential values, conclusions, or relationships in surrounding text.

[GitHub diagram support](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) · [W3C WAI image guidance](https://www.w3.org/WAI/tutorials/images/) · [Pinned AlderVale visual example](https://github.com/vixttha/AlderVale-Pact-of-Ten/blob/a6c2060b8175f505cc6327ccb5658cc00a458b24/README.md)

## Quickstart and adoption

Get a reader to a first meaningful action.

- [One prominent first action](techniques/one-prominent-first-action.md) — Lead with a recognizable task such as play, try, install, or adopt.
- [Provide a starter control map](techniques/provide-a-starter-control-map.md) — List the actions a player needs in the first minute and map them to each supported input type. Point to remapping settings where they exist.
- [Prerequisites next to the task](techniques/prerequisites-next-to-the-task.md) — Name tools, versions, access, and prior setup before any commands depend on them.
- [Show the permissions automation needs](techniques/show-the-permissions-automation-needs.md) — Name the caller permissions the example needs and what each one allows. For reusable workflows, state where those permissions must be granted.
- [Link a parts list for the hardware revision](techniques/link-a-parts-list-for-the-hardware-revision.md) — Give builders a bill of materials that matches the design they are assembling. Include part identifiers, quantities, and any documented substitutions, with a way to map each item to the design.
- [Match firmware to the physical hardware revision](techniques/match-firmware-to-the-physical-hardware-revision.md) — Help readers identify the device revision and map it to the correct build or download target. QMK distinguishes buildable keyboard revisions and documents target selection.
- [Set a time and cost expectation before setup](techniques/set-a-time-and-cost-expectation-before-setup.md) — State how long the example usually takes and whether it can create billable resources, with a link to current terms when pricing depends on an account or provider. AWS examples show
- [Write a copyable Quickstart](techniques/copyable-quickstart.md) — Give readers ordered commands they can paste into the supported shell.
- [Separate platform commands](techniques/separate-platform-commands.md) — Label POSIX and PowerShell paths where their commands differ.
- [Installation methods](techniques/installation-methods.md) — Distinguish packages, installers, source builds, and other supported options.
- [Show how to enable optional capabilities](techniques/show-how-to-enable-optional-capabilities.md) — Identify what the base install enables and which feature flag or package extra enables each optional capability. Put optional setup beside the example that requires it. Tokio documents the default and the features readers can select.
- [Pair the install name with the name used in code](techniques/pair-the-install-name-with-the-name-used-in-code.md) — When distribution, import, or executable names differ, show the exact names together so readers can connect the installation step to the first use. The Python Packaging User Guide illustrates this with the Pillow distribution and its PIL import.
- [Identify required assets distributed separately](techniques/identify-required-assets-distributed-separately.md) — State which graphics, sound, models, or other runtime assets the checkout needs. Link their maintained source and say which installation routes fetch them automatically.
- [Explain how to obtain restricted inputs](techniques/explain-how-to-obtain-restricted-inputs.md) — Give each restricted input an authorized acquisition route and name the eligibility, training, agreement, or approved environment that applies. Identify affected steps and the role or provider that handles access requests. [Social Science Data Editors README template](https://github.com/social-science-data-editors/template_README/blob/development/template-README.md) · [UK Data Service controlled access](https://ukdataservice.ac.uk/find-data/access-conditions/secure-application-requirements/)
- [Describe what the installer changes](techniques/describe-what-the-installer-changes.md) — Tell readers where binaries or files are installed, which persistent user settings change, and what supported option controls those changes. uv documents its installation directory and shell-profile behavior.
- [Label ownership of installation channels](techniques/label-ownership-of-installation-channels.md) — Identify who maintains and supports each package or installer so readers know where to report installation problems. GitHub CLI links community-supported routes separately.
- [Starting directory and checkout](techniques/starting-directory-and-checkout.md) — State where commands begin and which revision or project root they expect.
- [List the local service URLs by purpose](techniques/list-the-local-service-urls-by-purpose.md) — When setup starts several services, tell readers which address opens the app, dashboard, API, or other local tool. Supabase CLI labels the addresses it prints for its development stack.
- [Safe configuration example](techniques/safe-configuration-example.md) — Use labeled placeholders and explain where values belong.
- [Give service examples a sandbox route](techniques/give-service-examples-a-sandbox-route.md) — Name the sandbox or mock used by the example and state what effects it simulates. Label the difference from live operation so readers know where the example can be run.
- [Offer an importable API request collection](techniques/offer-an-importable-api-request-collection.md) — Link a reusable request collection so readers can run the same requests in their API client. Identify the target environment and show which values they need to supply locally.
- [Show configuration precedence](techniques/show-configuration-precedence.md) — Explain which setting wins when flags, environment variables, configuration files, and defaults disagree. Give one concrete conflict example in the supporting reference. Terraform documents the order for root module input variables.
- [Sample fixture or starter input](techniques/sample-fixture-or-starter-input.md) — Provide a small known input that readers can use immediately.
- [Provide a shareable substitute for restricted data](techniques/provide-shareable-substitute-for-restricted-data.md) — Offer a documented, structurally compatible sample when real inputs cannot be distributed. Tell readers which checks the sample supports and which findings require the authorized inputs. Keep the sample path clearly labeled in the run instructions. [World Bank synthetic-data verification guidance](https://github.com/worldbank/wb-reproducible-research-repository/blob/main/guidance_note_wb.md#packages-with-restricted-or-confidential-data)
- [Guest or offline first run](techniques/guest-or-offline-first-run.md) — Offer a first-use path with minimal account or network dependencies when supported.
- [Show how to prepare an offline install](techniques/show-how-to-prepare-an-offline-install.md) — Separate gathering dependencies on a connected machine from installing the staged set on the offline target. State which platform and runtime the bundle must match. pip documents both stages.
- [Offer an isolated trial command](techniques/offer-an-isolated-trial-command.md) — Give the reader a short way to try a tool without installing it into their project. State what runner is required and what can be cached. uv demonstrates a temporary tool environment with `uvx`.
- [Link directly to a project-configured workspace](techniques/link-directly-to-a-project-configured-workspace.md) — Point readers to a preconfigured development workspace tied to the repository and intended branch. State what account or local tooling it needs. GitHub Codespaces and VS Code Dev Containers document repository links for this.
- [Prerequisite or installation check](techniques/prerequisite-or-installation-check.md) — Show a fast way to check that the local environment is ready before the demo.
- [Copy-in or template adoption path](techniques/copy-in-or-template-adoption-path.md) — Identify what to copy, where it goes, and how to check the resulting project.
- [Upgrade or migration route](techniques/upgrade-or-migration-route.md) — Name the starting version, intended destination, and relevant migration guide.
- [Show the order for upgrading multiple components](techniques/show-the-order-for-upgrading-multiple-components.md) — When components evolve independently, show the upgrade sequence and which version combinations can coexist during the transition. Kubernetes documents both the skew limits and the supported component order.
- [Give readers an upgrade preflight](techniques/give-readers-an-upgrade-preflight.md) — Link a compatibility check readers can run before an upgrade changes their existing installation. Explain which findings block the upgrade and where to resolve them. PostgreSQL documents a check-only path for pg_upgrade.
- [Cleanup or reset instructions](techniques/cleanup-or-reset-instructions.md) — Show how a reader can leave a temporary demo or restore a clean starting point.
- [Explain what uninstall removes and retains](techniques/explain-what-uninstall-removes-and-retains.md) — State which commands or files uninstall removes and what happens to data, configuration, caches, or installed components. Point to the data-preservation path when it matters. Docker Desktop distinguishes uninstall effects from backup and restore.
- [Preview changes before applying them](techniques/preview-changes-before-applying-them.md) — When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. Explain which changes the preview can predict. Terraform documents its plan separately from apply.

[Google code-sample guidance](https://developers.google.com/style/code-samples) · [Pinned BART Quickstart](https://github.com/vixttha/Blender-Agent-Refinement-Toolkit/blob/3e7f9e02e61739825b56bcafecebbd0221cc9657/README.md) · [Pinned template adoption guide](https://github.com/vixttha/Brand-Identity-Template/blob/87d0f9aedbe69ca4b16815d6b3329efcf5889da9/README.md)

## First result and recovery

Help the reader recognize success and get unstuck.

- [Show a recognizable first result](techniques/first-success-milestone.md) — Tell the reader what success looks like immediately after the first real task.
- [Expected output contract](techniques/expected-output-contract.md) — Separate stable result fields from variable example values when exact comparison matters.
- [Give a readiness check before the first request](techniques/give-a-readiness-check-before-the-first-request.md) — After the startup command, show what indicates the dependency can accept traffic and how the reader can check it. A service may be running before its dependencies are ready.
- [Document the scripting interface](techniques/document-the-scripting-interface.md) — Show where scripts can find structured output and which outcomes return which exit codes. Include command-specific exceptions when they affect automation. GitHub CLI documents both formatting and exit behavior.
- [Show how to retrieve every page of results](techniques/show-how-to-retrieve-every-page-of-results.md) — Give an example that spans multiple pages, follows the continuation link or cursor, and states when to stop. GitHub’s REST guide demonstrates following the next-page link until it is absent.
- [Save or persistence checkpoint](techniques/save-or-persistence-checkpoint.md) — Tell readers what should survive a restart and how to confirm it.
- [Map application files by purpose](techniques/map-application-files-by-purpose.md) — List the locations for user data, configuration, runtime state, and cache on supported platforms. Identify overrides and distinguish files a reader needs to preserve from data the application can rebuild.
- [State which saved data a release can open](techniques/state-which-saved-data-a-release-can-open.md) — Name which older saves, archives, or project files the new version can read, and describe rollback separately where supported. OpenTTD documents loading saves from older revisions.
- [Show a restore check against a separate destination](techniques/show-a-restore-check-against-a-separate-destination.md) — Pair a backup path with a small restore exercise into a separate destination and show what to inspect in the restored copy. The restic restore guide explains selecting the snapshot and destination.
- [First successful result link](techniques/first-successful-result-link.md) — Point to the file, page, or artifact the task created so it is easy to inspect.
- [Next action after success](techniques/next-action-after-success.md) — Offer a natural second task once the first one works.
- [Put a practice task before its worked solution](techniques/put-a-practice-task-before-its-worked-solution.md) — When the README is also a learning guide, give readers a short task and a way to check their attempt. Put the worked answer behind a labeled section or link. The Carpentries uses separate challenge and solution blocks.
- [Recovery beside the failed step](techniques/recovery-beside-the-failed-step.md) — Put a common failure and its recovery close to the command or action that produces it.
- [Explain what happens when a step is repeated](techniques/explain-what-happens-when-a-step-is-repeated.md) — State whether repeating a command converges on the same result, resumes work, or creates another copy. Ansible’s module guide describes idempotency as a behavior that module authors should provide. Check the actual commands before promising it.
- [Document what happens with concurrent writers](techniques/document-what-happens-with-concurrent-writers.md) — Say which shared state is protected, when writers wait or fail, and whether the behavior depends on the storage backend or deployment mode. Terraform scopes locking to supported backends. SQLite distinguishes concurrent readers from writers in WAL mode.
- [Document automatic retry boundaries](techniques/document-automatic-retry-boundaries.md) — Tell automated readers which responses allow another attempt, which server signal controls the delay, and when retries should stop. GitHub’s REST guidance distinguishes waiting according to response headers from persisting after repeated failures.
- [Diagnostic decision guide](techniques/diagnostic-decision-guide.md) — Route different symptoms to the relevant fix instead of listing generic troubleshooting.
- [Separate diagnostic capture from sharing](techniques/separate-diagnostic-capture-from-sharing.md) — Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. Docker distinguishes diagnostic capture and upload. Atlassian documents support-bundle anonymization.
- [Show how to activate an installed extension](techniques/show-how-to-activate-an-installed-extension.md) — Name the first command, view, or event that activates the extension and the behavior a reader should see. VS Code distinguishes installing an extension from activating it on a matching event.
- [Known limitations and workarounds](techniques/known-limitations-and-workarounds.md) — State a known constraint and the currently supported path around it.
- [Explain defaults that change what readers see](techniques/explain-defaults-that-change-what-readers-see.md) — Name the input the tool omits or transforms by default, what a reader may miss, and how to change the behavior. ripgrep puts its default exclusions near its opening description.

[Pinned Veraphify result example](https://github.com/vixttha/Veraphify/blob/88d5d08cd8c80de3927858685878e51b6d7c69b8/README.md) · [README HQ registry](https://github.com/vixttha/README-HQ/blob/8d50caec2bc6fcb998994a1fd302294a029325f9/techniques/registry.json)

## Navigation and accessibility

Get readers to the right information with minimal scanning.

- [Route by reader task](techniques/role-based-entry-points.md) — Give distinct reader goals clear routes from the same homepage.
- [Relative navigation](techniques/relative-navigation.md) — Link same-checkout guides and assets with paths relative to the Markdown file.
- [Descriptive link labels](techniques/descriptive-link-labels.md) — Use text that tells the reader where the link goes or what it does.
- [Clear heading hierarchy](techniques/clear-heading-hierarchy.md) — Organize sections in a predictable structure for visual scanning and assistive navigation.
- [Table of contents or jump links](techniques/table-of-contents-or-jump-links.md) — Expose major sections when the page is long enough to need them.
- [Section deep links](techniques/section-deep-links.md) — Send the reader to the relevant part of a guide and recheck anchors when headings change.
- [Send readers to docs for their installed version](techniques/send-readers-to-docs-for-their-installed-version.md) — Label stable and development docs links so readers can match them to the version they are using. A branch README can link multiple editions if its audience spans supported releases.
- [Progressive disclosure](techniques/progressive-disclosure.md) — Collapse optional details or move them to a clearly labeled supporting document.
- [Use labeled callouts at the point of action](techniques/use-labeled-callouts-at-the-point-of-action.md) — Use short labeled notices for important context or consequences beside the relevant step. Keep essential information readable in plain text when the renderer handles callouts differently.
- [Give color-coded information a text label](techniques/give-color-coded-information-a-text-label.md) — Label states, branches, or series in words when color conveys their meaning. Readers should still understand a status table or diagram with the colors removed.
- [Separate guide types](techniques/separate-guide-types.md) — Route readers to a tutorial, how-to, reference, or explanation according to their task.
- [Give each public package its own README entry point](techniques/give-each-public-package-its-own-readme-entry-point.md) — Put a short orientation in the package directory so someone entering through a deep link can find its purpose, setup, and supporting docs. Google’s README guide calls this out for package directories.
- [Concise comparison table](techniques/concise-comparison-table.md) — Present repeated choices in a table when readers need to compare the same attributes.
- [Language routing](techniques/language-routing.md) — Link translated docs and make the expected language clear.
- [Track the source revision of translations](techniques/track-the-source-revision-of-translations.md) — Link a translated README to its original and record which revision or release it follows. This lets maintainers identify what needs updating and readers find the source text when needed. Kubernetes documents its upstream-first translation workflow.
- [Task-local help link](techniques/task-local-help-link.md) — Put the relevant support path beside a high-friction step.
- [Consistent terms](techniques/consistent-terms.md) — Use the same names for actions and objects as the code, UI, and linked instructions.

[GitHub README and section links](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) · [W3C accessible writing](https://www.w3.org/WAI/tips/writing/) · [Diátaxis documentation types](https://diataxis.fr/start-here/)

## Verification and trust

Make public claims traceable and scoped.

- [Execute the documented walkthrough](techniques/exact-revision-walkthrough.md) — Replay the reader’s published steps at the named revision and verify the result.
- [Turn examples into regression tests](techniques/turn-examples-into-regression-tests.md) — Generate test cases from examples in the maintained documentation source so changing an example also changes what gets tested. jq’s docs README describes the process and its Makefile connects manual examples to the test suite.
- [Permanent proof links](techniques/permanent-proof-links.md) — Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest.
- [Label the scope of compatibility evidence](techniques/claim-scope-labels.md) — State the version, platform, capability, and checks that support a compatibility claim. [Kubernetes client and server compatibility example](https://github.com/kubernetes-client/python/blob/92f5111c5b27dcc3004314552165d5da2190d73e/README.md#L112-L151)
- [Declared versus observed checks](techniques/declared-versus-observed-evidence.md) — Show which checks were required and which actually ran, passed, failed, or were skipped.
- [Map each claim to the check that can reproduce it](techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) — Pair the claim or reported result with its command, expected outcome, and the data it produces. Label claims that fall outside the reproduction instructions.
- [State how close a rerun must get](techniques/state-how-close-a-rerun-must-get.md) — Define the acceptance threshold for numerical or stochastic outputs. Specify the metric, comparison rule, and tolerance, and explain which exact outputs or invariants still need to match. [ACM CCS artifact evaluation](https://sigsac.org/ccs/CCS2025/call-for-artifacts/) · [Computational reproduction package guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059663/)
- [Published release link](techniques/published-release-link.md) — Give a direct path to the release named in the README and its release notes.
- [Artifact verification instructions](techniques/artifact-verification-instructions.md) — Explain how to compare a downloaded artifact with its recorded digest.
- [Show how to verify the artifact’s producer](techniques/show-how-to-verify-the-artifact-s-producer.md) — Where a release provides a signed attestation, show how to verify it against the expected repository or workflow. This lets readers check build origin as well as artifact identity.
- [Combined-commit proof](techniques/combined-commit-proof.md) — Tie a merge-readiness claim to tests on the exact combined content.
- [Lightweight link verification](techniques/lightweight-link-verification.md) — Check that critical relative targets and anchors resolve at the claimed revision.
- [Publication-path verification](techniques/publication-path-verification.md) — Test links and assets from the path where the README will actually ship. The Python Packaging User Guide also runs this check against the built distribution.
- [Verify which README appears on the repository homepage](techniques/verify-which-readme-appears-on-the-repository-homepage.md) — When multiple eligible README files exist, check which one the host surfaces and publish the expected content there. GitHub checks `.github/`, the repository root, and `docs/` in that order.
- [Rendered review at two widths](techniques/rendered-review-at-two-widths.md) — Check the landing page on wide and narrow layouts for overflow or unreadable content.
- [Check keyboard navigation on the rendered README](techniques/check-keyboard-navigation-on-the-rendered-readme.md) — Use the keyboard on the published view to reach the primary links and any collapsible controls. Check for visible focus and an order that follows the content. W3C includes these in its preliminary accessibility checks.
- [Benchmark method and scope](techniques/benchmark-method-and-scope.md) — Describe the workload, environment, revision, and units beside a performance result.
- [Label which benchmark results can be compared](techniques/label-comparable-benchmark-results.md) — Group results by evaluation rules and explain what each group holds constant and what it permits entrants to change. Identify the reference baseline or quality target where it determines whether two results belong together. [MLPerf Training divisions](https://mlcommons.org/benchmarks/training/#divisions) · [MLPerf Endpoints divisions and scenarios](https://docs.mlcommons.org/endpoints-submission-docs/understand/divisions-and-scenarios/)
- [Report how much repeated measurements vary](techniques/report-repeated-measurement-variation.md) — Accompany a headline number with the number of runs, the summary statistic, and a suitable measure of spread or uncertainty. Name what changed across runs so readers can interpret the variation. [NeurIPS reporting checklist](https://neurips.cc/public/guides/PaperChecklist) · [MLPerf Training measurement rules](https://mlcommons.org/benchmarks/training/)
- [Disclose checks for training and evaluation overlap](techniques/disclose-training-evaluation-overlap-checks.md) — State what training or tuning sources were checked for overlap with the evaluation set, how matches were handled, and which inputs were unavailable for checking. Link the underlying protocol when it affects how readers interpret reported scores. [Phi-4-mini-instruct model card](https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/README.md)
- [Show a benchmark case that changes the takeaway](techniques/show-a-benchmark-case-that-changes-the-takeaway.md) — Beside a favorable result, include a reproducible workload or flag change that reduces the advantage or changes performance. ripgrep shows performance cliffs and cases with many matches.
- [Break down evaluation results by meaningful groups](techniques/break-down-evaluation-by-meaningful-groups.md) — Show comparable metrics for relevant populations, languages, or operating conditions alongside aggregate results. Identify the slices actually evaluated and provide the sample sizes or coverage limits readers need to interpret the scores. [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) · [Google evaluation guidance](https://developers.google.com/machine-learning/crash-course/fairness/evaluating-for-bias)
- [Clean consumer adoption test](techniques/clean-consumer-adoption-test.md) — Verify documented copy-in or install steps in a fresh consumer project.
- [Offer a smoke test and a full reproduction separately](techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) — Use a small run to establish that setup works and a separate run to reproduce the full result. State the inputs, expected outputs, and resource needs for each.
- [Provide a way to verify saved results without rerunning everything](techniques/verify-saved-results-without-full-rerun.md) — Link precomputed outputs or intermediate results, their integrity checks, and the scripts or inputs that produced them. State what readers can check using the saved artifacts and which claims still require a fresh run. [World Bank guidance for computationally intensive packages](https://github.com/worldbank/wb-reproducible-research-repository/blob/main/guidance_note_wb.md#computationally-intensive-packages)
- [Snapshot source identity](techniques/snapshot-source-identity.md) — Record the origin and digest of frozen README or asset bytes when exact archival identity matters.

[GitHub file permalinks](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files) · [GitHub artifact validation](https://docs.github.com/en/actions/tutorials/store-and-share-data#validating-artifacts) · [Pinned audit receipt](https://github.com/vixttha/README-HQ/blob/2f66dd6aa23928716f645cfebdce462b7574c4b3/audit/evidence/v0.0.6.67-full-stack.json) · [README HQ registry](https://github.com/vixttha/README-HQ/blob/8d50caec2bc6fcb998994a1fd302294a029325f9/techniques/registry.json)

## Handoff and maintenance

Help the next owner, contributor, or agent take responsibility for the project.

- [Link authoritative agent instructions](techniques/agent-instruction-pointer.md) — Point an agent to the repository’s applicable instructions from the README.
- [Developer entry point](techniques/developer-entry-point.md) — Link the source layout, setup, and shortest routine development check.
- [Contribution route](techniques/contribution-route.md) — Point to contribution rules, issue templates, and where work is reviewed.
- [Recognize contribution types beyond code](techniques/recognize-contribution-types-beyond-code.md) — Label what people contributed, such as documentation, design, translation, or testing, in the README or linked credits. The All Contributors specification describes these recognitions and a generated contributor table.
- [Explain where project decisions are made](techniques/explain-where-project-decisions-are-made.md) — Link a project’s governance and identify who makes major decisions. Give proposals a route when that route differs from submitting a patch. Kubernetes’s steering README describes its decision-making scope and links its charter.
- [Support and issue route](techniques/support-and-issue-route.md) — Tell readers where to report a bug or ask for help and what evidence to include.
- [License and reuse link](techniques/license-and-reuse-link.md) — Point to the actual terms and distinguish project assets with different terms.
- [Attribution and data provenance](techniques/attribution-and-data-provenance.md) — Link the source and terms for material external assets or datasets.
- [Route readers to editable designs and manufacturing exports](techniques/route-readers-to-editable-designs-and-manufacturing-exports.md) — Give separate links to the preferred files for modifying the design, files prepared for fabrication, and human-readable drawings where provided. Label the toolchain and revision that produced the exports.
- [Include a data dictionary for shared datasets](techniques/include-a-data-dictionary-for-shared-datasets.md) — Explain file relationships, field names, units, and missing-value codes so another person can interpret the data. Link the full dictionary when it needs its own file.
- [Show how source data becomes published files](techniques/trace-source-data-to-published-files.md) — Trace each important derived file to its source inputs and the processing stage that produced it. Link the scripts or workflow and call out filtering, aggregation, or normalization decisions that affect reuse. [Dryad data documentation](https://datadryad.org/help/guides/best_practices) · [DVC pipeline dependencies and outputs](https://doc.dvc.org/user-guide/pipelines/defining-pipelines)
- [Explain how dataset splits were made](techniques/explain-dataset-split-construction.md) — Name the purpose, size, and construction rule for each partition. State which unit is kept together within a single partition, such as a speaker or account, and show readers how to select the intended split. [Samrómur speech dataset README](https://huggingface.co/datasets/language-and-voice-lab/samromur_asr) · [scikit-learn grouped splits](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html)
- [Explain how dataset labels were assigned](techniques/explain-dataset-label-assignment.md) — Document the annotation task and label rules. Link annotator instructions and describe how disagreement was handled or measured at the level readers will use, such as records, spans, or tokens. [RefRESD dataset README](https://huggingface.co/datasets/eleftheria/refresd/blob/33c084dafbec95b939fdd16be527d74fcefdc406/README.md) · [Hugging Face dataset card template](https://huggingface.co/datasets/templates/dataset-card-example/blob/main/README.md?code=true)
- [Explain uncertainty in published measurements](techniques/explain-measurement-uncertainty.md) — Identify the fields or derived values affected by measurement uncertainty. Define the error or confidence quantities, their units and interpretation, and the method used to estimate them where these details affect reuse. [USGS data-quality guidance](https://www.usgs.gov/data-management/documenting-data-quality-considerations) · [NIST guidance on reporting measurement uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty)
- [Security reporting route](techniques/security-reporting-route.md) — Link the project’s supported private disclosure process when applicable.
- [Citation instructions](techniques/citation-instructions.md) — Point researchers to the maintained citation metadata where appropriate.
- [Cite the exact subset of changing data](techniques/cite-exact-subset-of-changing-data.md) — When a result depends on a filtered subset of a changing data source, record the query or selection rules and the data version or timestamp. Link a persistent identifier for the versioned query or a frozen subset when available. [Research Data Alliance dynamic data citation recommendations](https://doi.org/10.15497/RDA00132)
- [Changelog and version navigation](techniques/changelog-and-version-navigation.md) — Show where release history lives and which version the reader is viewing.
- [Give a deprecation notice a replacement and timeline](techniques/give-a-deprecation-notice-a-replacement-and-timeline.md) — Name the affected interface, link the replacement or migration route, and distinguish the deprecation date from any planned retirement date. Link the authoritative policy when it governs multiple interfaces.
- [Identify the source of truth when repositories are mirrored](techniques/identify-the-source-of-truth-when-repositories-are-mirrored.md) — Name the canonical repository and explain which revision identifiers to cite from a mirror. SQLite’s GitHub README points to Fossil and tells readers where to find the official check-in name.
- [Turn an archived README into a handoff](techniques/turn-an-archived-readme-into-a-handoff.md) — Put the maintained successor and new project name, if any, at the top of the archive. State what remains accessible at the old location. Prisma Next explains its move and archive status before its historical README content.
- [Human guide for a structured inventory](techniques/human-guide-for-a-structured-inventory.md) — Pair a machine-readable manifest with an explanation of its reader-facing purpose.
- [Link the machine-readable interface contract](techniques/link-the-machine-readable-interface-contract.md) — Point to the specification or schema for the interface addressed by the README and identify its version. Integrators can inspect operations and field requirements in the contract while following the short example in the README.
- [Show how another workflow consumes an output](techniques/show-how-another-workflow-consumes-an-output.md) — Document output names and show a caller reading one of those outputs. Demonstrate the boundary between steps or jobs when it changes the syntax.
- [State what event consumers can assume about delivery](techniques/state-what-event-consumers-can-assume-about-delivery.md) — Say whether event delivery can repeat or arrive out of order and where to find the identifier needed to recognize a repeat. Stripe’s webhook guidance documents both cases.
- [Generate repetitive README sections from their source](techniques/generate-repetitive-readme-sections-from-their-source.md) — Generate sections such as configuration inputs or outputs from their authoritative definitions. Bound generation with file markers so authored explanations stay editable. terraform-docs documents an injected section between comments.
- [Reuse a README as the package listing](techniques/reuse-a-readme-as-the-package-listing.md) — Wire the maintained README into package metadata so package users see the same introduction in their registry. Check the description from the built package and resolve links in the target renderer.
- [Expose discovery metadata through the README](techniques/expose-discovery-metadata-through-the-readme.md) — Use host-supported metadata for fields such as dataset language, license, tags, and file layout. Hugging Face renders a dataset README as a card and uses its YAML fields for discovery and configuration.
- [Independent version lines](techniques/independent-version-lines.md) — Name the product, README, or collection beside each version when their release lines differ.
- [Versioned section map](techniques/versioned-section-map.md) — Provide a path to find corresponding sections across archived READMEs.
- [Draft, archive, and publication stages](techniques/draft-archive-and-publication-stages.md) — Keep proposed text, frozen snapshots, and the published default-branch README distinguishable.

[GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) · [Pinned Brand Identity Template](https://github.com/vixttha/Brand-Identity-Template/blob/87d0f9aedbe69ca4b16815d6b3329efcf5889da9/README.md) · [README HQ registry](https://github.com/vixttha/README-HQ/blob/8d50caec2bc6fcb998994a1fd302294a029325f9/techniques/registry.json)

## Expand the map

Search titles and aliases before adding an entry. Reuse the existing record ID when the reader problem and the practice already match. Record a new technique when it does a distinct job. The [research guide](RESEARCH.md) explains how to move a candidate into the catalog.

## Additional cross-domain practices

- [State supported release lifetimes](techniques/state-supported-release-lifetimes.md) — Show which release series receive fixes and when support ends.
- [Pin a container image and platform](techniques/pin-container-image-and-platform.md) — Identify the immutable image digest and platform used by an example.
- [Declare the public interface boundary](techniques/declare-public-interface-boundary.md) — Identify which APIs carry compatibility commitments and which are internal.

## Portfolio intelligence and independent workspace documentation

- [Document an independent branch workspace directory](techniques/document-independent-branch-workspace-directory.md) — bnai: A repository has durable branch-local development tools or knowledge workspaces.
- [Label cached data freshness](techniques/label-cached-data-freshness.md) — offline: A dashboard or query tool can return cached data without contacting its source.
- [Disclose inventory coverage and unknowns](techniques/disclose-inventory-coverage-and-unknowns.md) — sync: An inventory or search result depends on credentials, query scope or partial retrieval.
- [Explain identity across renames and transfers](techniques/explain-identity-across-renames-and-transfers.md) — continuity: A tool persists records whose source repository name or location can change.

## Specialist practices: api

- [Map authentication requirements per operation](techniques/operation-authentication-matrix.md) — Public and authenticated API operations differ.
- [Document structured API error responses](techniques/document-structured-api-error-responses.md) — Clients need to distinguish failures with the same status code.
- [Show API server selection rules](techniques/show-api-server-selection-rules.md) — A contract exposes multiple server addresses.
- [Document callback registration lifecycle](techniques/document-callback-registration-lifecycle.md) — An API sends asynchronous callbacks tied to a client operation.
- [Explain alternative authentication requirements](techniques/explain-alternative-authentication-requirements.md) — A contract supports alternative or jointly required credentials.

## Specialist practices: terraform

- [Document provider source and version constraints](techniques/document-provider-source-and-version-constraints.md) — Infrastructure modules depend on registry providers.
- [Distinguish root and child module configuration](techniques/distinguish-root-and-child-module-configuration.md) — A reusable module is configured by a caller.
- [Document module input and output units](techniques/document-module-input-output-units.md) — A module exposes typed inputs and outputs with operational meaning.
- [Explain infrastructure state exposure](techniques/explain-infrastructure-state-exposure.md) — An infrastructure tool persists sensitive state.
- [Separate stateful and replaceable resource lifecycles](techniques/separate-stateful-and-replaceable-resource-lifecycles.md) — A deployment contains durable data and disposable compute.

## Specialist practices: pwa

- [Distinguish web installability from offline support](techniques/distinguish-web-installability-from-offline-support.md) — A web app can be installed but not necessarily used offline.
- [Document installed web app instance boundaries](techniques/document-installed-web-app-instance-boundary.md) — Browser-installed apps have separate local storage contexts.
- [Document service worker update activation](techniques/document-service-worker-update-activation.md) — A new web build may coexist with an older active worker.
- [Map offline feature availability](techniques/map-offline-feature-availability.md) — Offline behavior differs by task.
- [Document browser storage eviction risk](techniques/document-browser-storage-eviction-risk.md) — Browser storage is used for valuable local data.

## Specialist practices: mobile

- [Document deep-link domain association](techniques/document-deep-link-domain-association.md) — A mobile app claims verified links from a web domain.
- [Document the permission request moment](techniques/document-permission-request-moment.md) — Mobile features request runtime permissions only when needed.
- [Document denied or revoked permission behavior](techniques/document-denied-or-revoked-permission-behavior.md) — A user may deny or revoke an app permission.

## Specialist practices: kubernetes

- [Distinguish startup readiness and liveness probes](techniques/distinguish-startup-readiness-liveness-probes.md) — A deployed service has several health signals with different consequences.
- [Document disruption budget scope](techniques/document-disruption-budget-scope.md) — A workload relies on availability controls during maintenance.

## Specialist practices: containers

- [Document container build context](techniques/document-container-build-context.md) — The same Dockerfile can be built from different context paths.
- [Document container build stage targets](techniques/document-container-build-stage-targets.md) — A container build exposes multiple named stages or targets.
- [Separate build secrets from runtime configuration](techniques/separate-build-secrets-from-runtime-configuration.md) — A build requires credentials distinct from application configuration.
- [Document container runtime user and writable paths](techniques/document-container-runtime-user-and-writable-paths.md) — An image runs with a particular user and persistence layout.

## Specialist practices: supply-chain

- [Separate provenance and SBOM attestations](techniques/separate-provenance-and-sbom-attestations.md) — A project publishes multiple types of artifact attestation.
- [Document offline attestation trust material](techniques/document-offline-attestation-trust-material.md) — A consumer must verify artifact attestations without network access.

## Specialist practices: ci

- [Document CI artifact retention window](techniques/document-ci-artifact-retention-window.md) — Evidence links depend on CI artifact retention.
- [Map deployment environments to targets](techniques/map-deployment-environments-to-targets.md) — A workflow can deploy to different environments.
- [Document superseded workflow run semantics](techniques/document-superseded-workflow-run-semantics.md) — New commits can cancel or queue earlier CI runs.

## Specialist practices: governance

- [Route path-specific maintainer ownership](techniques/route-path-specific-maintainer-ownership.md) — Different paths have different maintainers.
- [Distinguish private advisory and public disclosure](techniques/distinguish-private-advisory-and-public-disclosure.md) — A repository supports coordinated vulnerability handling.

## Specialist practices: ai-ml

- [Document model pipeline task metadata](techniques/document-model-pipeline-task-metadata.md) — A model host discovers supported tasks through card metadata.
- [Link evaluation results to dataset identity](techniques/link-evaluation-results-to-dataset-identity.md) — Model scores are reported for named evaluation datasets.
- [Document model library integration metadata](techniques/document-model-library-integration-metadata.md) — A model host uses library metadata for loading routes.
- [Document model license metadata alignment](techniques/document-model-license-metadata-alignment.md) — A model host displays license metadata separately from license files.

## Documentation practices: writing

- [State the action before its explanatory detail](techniques/state-the-action-before-its-explanatory-detail.md) — A numbered procedure contains rationale and actions.
- [Identify the interface before the control](techniques/identify-the-interface-before-the-control.md) — The same control name appears in several screens.
- [Split a choice from the action sequence](techniques/split-a-choice-from-the-action-sequence.md) — An optional branch interrupts a mandatory procedure.
- [Name the actor in a multi-role procedure](techniques/name-the-actor-in-a-multi-role-procedure.md) — A task switches from developer to administrator or operator.
- [Document a waiting state and its completion signal](techniques/document-a-waiting-state-and-its-completion-signal.md) — A step initiates an operation that takes time.
- [State when a step is intentionally optional](techniques/state-when-a-step-is-intentionally-optional.md) — A workflow includes a useful but nonessential action.
- [Clarify whether a step is repeated per item](techniques/clarify-whether-a-step-is-repeated-per-item.md) — A task applies to multiple files, modules or accounts.
- [Expose the procedure starting state](techniques/expose-the-procedure-starting-state.md) — An action depends on a particular UI state or prior session.
- [Disambiguate destructive and non-destructive choices](techniques/disambiguate-destructive-and-non-destructive-choices.md) — A UI presents similarly named actions with different side effects.
- [Explain what a completed step changes](techniques/explain-what-a-completed-step-changes.md) — The effect of a procedure is not immediately visible.

## Documentation practices: code-presentation

- [Distinguish command grammar from executable input](techniques/distinguish-command-grammar-from-executable-input.md) — A reference describes a family of possible commands.
- [Explain mutually exclusive command options](techniques/explain-mutually-exclusive-command-options.md) — A CLI exposes alternatives that cannot be used together.
- [Document option scope before and after a subcommand](techniques/document-option-scope-before-and-after-a-subcommand.md) — A CLI interprets options differently at different command levels.
- [Identify the argument separator](techniques/identify-the-argument-separator.md) — A command forwards arguments to another program or accepts names resembling options.
- [Document shell quoting for paths with spaces](techniques/document-shell-quoting-for-paths-with-spaces.md) — Commands accept user-controlled paths.
- [Distinguish environment assignment from command arguments](techniques/distinguish-environment-assignment-from-command-arguments.md) — Configuration examples mix shell variables and CLI flags.
- [Show literal versus substituted example values](techniques/show-literal-versus-substituted-example-values.md) — Sample commands contain values readers must replace.
- [Show line continuation for the actual shell](techniques/show-line-continuation-for-the-actual-shell.md) — A long command spans several display lines.
- [Explain interactive input boundaries](techniques/explain-interactive-input-boundaries.md) — An example requires responses to prompts.
- [Document standard input and output piping](techniques/document-standard-input-and-output-piping.md) — A tool consumes or emits streamed data.

## Documentation practices: information-design

- [Introduce the decision a table supports](techniques/introduce-the-decision-a-table-supports.md) — A README uses a comparison table.
- [Define the meaning of unavailable table cells](techniques/define-the-meaning-of-unavailable-table-cells.md) — A matrix contains missing or inapplicable entries.
- [Keep a single comparison dimension per column](techniques/keep-a-single-comparison-dimension-per-column.md) — A table mixes several properties within one cell.
- [Use a list instead of a layout-only table](techniques/use-a-list-instead-of-a-layout-only-table.md) — A table is used merely to arrange prose or controls.
- [Identify row scope in complex matrices](techniques/identify-row-scope-in-complex-matrices.md) — A comparison row describes one of several variants with similar names.
- [Keep critical prose outside a wide matrix](techniques/keep-critical-prose-outside-a-wide-matrix.md) — A matrix is too wide for narrow viewports.
- [Mark a table's data cutoff](techniques/mark-a-table-s-data-cutoff.md) — A matrix describes changing measurements or statuses.
- [Sort comparison entries by reader decision](techniques/sort-comparison-entries-by-reader-decision.md) — A long matrix includes many equivalent-looking choices.
- [Keep related table units in headers](techniques/keep-related-table-units-in-headers.md) — A matrix reports numeric values of different types.
- [Separate baseline and optional feature cells](techniques/separate-baseline-and-optional-feature-cells.md) — A feature matrix mixes included and opt-in behavior.

## Documentation practices: accessibility

- [Keep executable examples as selectable text](techniques/keep-executable-examples-as-selectable-text.md) — An image depicts a terminal or source snippet.
- [Replace position-only navigation instructions](techniques/replace-position-only-navigation-instructions.md) — An instruction depends on screen position.
- [Describe the meaning of a symbolic icon](techniques/describe-the-meaning-of-a-symbolic-icon.md) — A symbol carries a task-critical status or action.
- [Introduce abbreviations on first use](techniques/introduce-abbreviations-on-first-use.md) — A README uses unfamiliar acronyms.
- [Describe the reader goal rather than input device](techniques/describe-the-reader-goal-rather-than-input-device.md) — An instruction can be performed with multiple input methods.
- [Explain a focus transition after an action](techniques/explain-a-focus-transition-after-an-action.md) — A UI action moves focus to a different dialog or region.
- [Document the accessible product route](techniques/document-the-accessible-product-route.md) — A product offers a specific accessible mode or interaction path.
- [Avoid a visual-only legend](techniques/avoid-a-visual-only-legend.md) — A chart or architecture image uses markers or line styles.
- [Describe an image-linked destination](techniques/describe-an-image-linked-destination.md) — An image also serves as a navigation link.
- [Explain interaction without relying on hover](techniques/explain-interaction-without-relying-on-hover.md) — A README points to information shown by a hover interaction.

## Documentation practices: cli-search

- [Explain search exclusion precedence](techniques/explain-search-exclusion-precedence.md) — Search results depend on multiple exclusion sources.
- [Show hidden-file inclusion explicitly](techniques/show-hidden-file-inclusion-explicitly.md) — A search intentionally excludes hidden paths by default.
- [Explain binary detection boundaries](techniques/explain-binary-detection-boundaries.md) — A search tool treats binary content differently from text.
- [Document input encoding selection](techniques/document-input-encoding-selection.md) — A tool reads text that may use different encodings.
- [Explain literal versus pattern matching](techniques/explain-literal-versus-pattern-matching.md) — A search language interprets special characters.
- [Document case-matching policy](techniques/document-case-matching-policy.md) — Search defaults or options change case sensitivity.
- [Explain multiline matching capability](techniques/explain-multiline-matching-capability.md) — A query may span line boundaries.
- [Show file-type filter inclusion and exclusion](techniques/show-file-type-filter-inclusion-and-exclusion.md) — A search supports named file-type filters.
- [Distinguish a no-match result from a search failure](techniques/distinguish-a-no-match-result-from-a-search-failure.md) — An automated search consumes exit status.
- [Explain preprocessing before search](techniques/explain-preprocessing-before-search.md) — A search tool can transform supported inputs before matching.

## Documentation practices: shell-integration

- [Separate shell key bindings from binary availability](techniques/separate-shell-key-bindings-from-binary-availability.md) — An installed CLI offers optional shell integrations.
- [Name the shell initialization file affected](techniques/name-the-shell-initialization-file-affected.md) — Integration modifies shell startup configuration.
- [Distinguish current-session and future-session activation](techniques/distinguish-current-session-and-future-session-activation.md) — Shell configuration changes take effect at different times.
- [Document binding conflicts and override behavior](techniques/document-binding-conflicts-and-override-behavior.md) — A project adds shortcuts that may replace existing shortcuts.
- [Explain shell completion trigger behavior](techniques/explain-shell-completion-trigger-behavior.md) — A CLI offers special completion triggers.
- [Distinguish a shell plugin from its underlying tool](techniques/distinguish-a-shell-plugin-from-its-underlying-tool.md) — An editor or shell wrapper is released separately from a CLI.
- [Document input-source selection for interactive tools](techniques/document-input-source-selection-for-interactive-tools.md) — An interactive picker consumes different input sources depending on invocation.
- [Explain preview action side effects](techniques/explain-preview-action-side-effects.md) — An interactive UI invokes a preview command for selections.
- [Show multi-selection output semantics](techniques/show-multi-selection-output-semantics.md) — An interactive command permits selection of several items.
- [Document cancellation versus confirmed selection](techniques/document-cancellation-versus-confirmed-selection.md) — An interactive action can be dismissed.

## Documentation practices: python-packaging

- [Distinguish build backend from package runtime](techniques/distinguish-build-backend-from-package-runtime.md) — A Python project declares a build system separately from runtime dependencies.
- [Document dynamic package metadata origin](techniques/document-dynamic-package-metadata-origin.md) — A package derives version or other metadata at build time.
- [Distinguish optional extras from mandatory dependencies](techniques/distinguish-optional-extras-from-mandatory-dependencies.md) — A Python package exposes named dependency extras.
- [Document Python environment markers](techniques/document-python-environment-markers.md) — Package dependencies are conditional on interpreter or platform.
- [Identify package command entry points](techniques/identify-package-command-entry-points.md) — A distribution creates console or GUI entry points.
- [Distinguish distribution name from namespace package structure](techniques/distinguish-distribution-name-from-namespace-package-structure.md) — A project uses a shared or namespace import layout.
- [Document package metadata project URLs](techniques/document-package-metadata-project-urls.md) — A package registry exposes links derived from metadata.
- [Document source distribution versus wheel contents](techniques/document-source-distribution-versus-wheel-contents.md) — A package publishes different build artifact types.
- [Explain package data inclusion](techniques/explain-package-data-inclusion.md) — Runtime behavior depends on non-code files shipped with a Python package.
- [Document metadata interpreter constraints](techniques/document-metadata-interpreter-constraints.md) — A package declares supported Python versions in metadata.

## Documentation practices: rust-packaging

- [Explain Cargo default-feature behavior](techniques/explain-cargo-default-feature-behavior.md) — A Rust crate enables optional behavior by default.
- [Document Cargo additive feature composition](techniques/document-cargo-additive-feature-composition.md) — Multiple dependencies request crate features.
- [Document feature implication relationships](techniques/document-feature-implication-relationships.md) — One named build feature activates other features.
- [Describe incompatible feature selections](techniques/describe-incompatible-feature-selections.md) — A crate has genuinely conflicting build modes.
- [Separate feature availability from runtime activation](techniques/separate-feature-availability-from-runtime-activation.md) — A build includes optional code that still requires runtime configuration.
- [Explain dependency feature forwarding](techniques/explain-dependency-feature-forwarding.md) — A wrapper crate forwards selected features to a dependency.
- [Name the feature configuration used for examples](techniques/name-the-feature-configuration-used-for-examples.md) — A crate example requires a nondefault feature.
- [Document feature-dependent public API surface](techniques/document-feature-dependent-public-api-surface.md) — Public symbols are available only under certain build features.
- [Explain how downstream defaults are suppressed](techniques/explain-how-downstream-defaults-are-suppressed.md) — A consumer wishes to avoid optional dependency behavior.
- [Document feature test matrix boundaries](techniques/document-feature-test-matrix-boundaries.md) — A crate tests selected feature configurations rather than every subset.

## Documentation practices: go-modules

- [Document major-version import paths](techniques/document-major-version-import-paths.md) — A Go module has multiple semantic major releases.
- [Explain module replacement scope](techniques/explain-module-replacement-scope.md) — A Go workspace uses replace directives for development.
- [Document module exclusion behavior](techniques/document-module-exclusion-behavior.md) — A project excludes specific dependency versions in its root module.
- [Explain vendor-mode dependency selection](techniques/explain-vendor-mode-dependency-selection.md) — A Go repository maintains a vendor directory.
- [Distinguish module cache from vendored sources](techniques/distinguish-module-cache-from-vendored-sources.md) — A Go build can use local cached or vendored dependencies.
- [Document workspace membership boundaries](techniques/document-workspace-membership-boundaries.md) — A Go workspace spans several modules.
- [Explain private module retrieval configuration](techniques/explain-private-module-retrieval-configuration.md) — A Go project consumes private modules.
- [Document module graph selection semantics](techniques/document-module-graph-selection-semantics.md) — A dependency version list is not identical to the selected build graph.
- [Explain toolchain and language-version declarations](techniques/explain-toolchain-and-language-version-declarations.md) — A Go module declares a language version and may suggest a toolchain.
- [Document platform-specific build constraints](techniques/document-platform-specific-build-constraints.md) — A Go package selects source files by build constraints.

## Documentation practices: workflow-ci

- [Document workflow trigger event coverage](techniques/document-workflow-trigger-event-coverage.md) — A CI check runs only for selected events.
- [Explain workflow path filter applicability](techniques/explain-workflow-path-filter-applicability.md) — A CI job may not run for changes outside selected paths.
- [Document allowed-failure matrix entries](techniques/document-allowed-failure-matrix-entries.md) — A matrix intentionally permits selected experimental jobs to fail.
- [Explain matrix fail-fast cancellation](techniques/explain-matrix-fail-fast-cancellation.md) — A matrix can cancel remaining jobs after a failure.
- [Name the actual execution shell in CI](techniques/name-the-actual-execution-shell-in-ci.md) — A workflow uses runner-specific or explicit shells.
- [Document workflow job dependency order](techniques/document-workflow-job-dependency-order.md) — A job waits on named prerequisite jobs.
- [Distinguish workflow job output from an artifact](techniques/distinguish-workflow-job-output-from-an-artifact.md) — A downstream workflow consumes values or retained files.
- [Explain skipped workflow job conditions](techniques/explain-skipped-workflow-job-conditions.md) — A workflow has conditional jobs that may not run.
- [Document timeout applicability](techniques/document-timeout-applicability.md) — A workflow sets a time limit for a job or step.
- [Document reusable workflow input contracts](techniques/document-reusable-workflow-input-contracts.md) — One workflow calls another with named inputs.

## Documentation practices: embedded

- [Name the exact embedded board target](techniques/name-the-exact-embedded-board-target.md) — Firmware examples require a particular board variant.
- [Document hardware configuration overlays](techniques/document-hardware-configuration-overlays.md) — A firmware sample needs board-specific peripheral routing.
- [Distinguish generated hardware configuration from source inputs](techniques/distinguish-generated-hardware-configuration-from-source-inputs.md) — A build emits resolved hardware descriptions.
- [Document the expected serial console settings](techniques/document-the-expected-serial-console-settings.md) — A board reports results over a serial connection.
- [Explain peripheral bus address selection](techniques/explain-peripheral-bus-address-selection.md) — A board uses peripherals with configurable bus addresses.
- [Identify the required hardware wiring state](techniques/identify-the-required-hardware-wiring-state.md) — A firmware sample depends on a particular physical connection.
- [Describe hardware absence diagnostics](techniques/describe-hardware-absence-diagnostics.md) — A sample may continue or fail when a peripheral is absent.
- [Document the flashing target selection](techniques/document-the-flashing-target-selection.md) — A flashing tool can address more than one connected device.
- [Distinguish simulator from physical board outcomes](techniques/distinguish-simulator-from-physical-board-outcomes.md) — A firmware sample supports simulation and real hardware.
- [Describe hardware measurement calibration inputs](techniques/describe-hardware-measurement-calibration-inputs.md) — A peripheral reports values that depend on configuration or calibration.

## Documentation practices: electronics

- [Separate board power input from signal voltage](techniques/separate-board-power-input-from-signal-voltage.md) — A board accepts power at one voltage and signals at another.
- [Map pin aliases to physical connectors](techniques/map-pin-aliases-to-physical-connectors.md) — Software pin names differ from physical header markings.
- [Identify connector direction and orientation](techniques/identify-connector-direction-and-orientation.md) — A connector can be confused with a differently oriented view.
- [Explain shared peripheral pin multiplexing](techniques/explain-shared-peripheral-pin-multiplexing.md) — A board shares pins among peripheral functions.
- [Document power budget versus peripheral demand](techniques/document-power-budget-versus-peripheral-demand.md) — Attached modules draw power from a board supply.
- [Identify supported power-source combinations](techniques/identify-supported-power-source-combinations.md) — A hardware project has several power input options.
- [Document grounding and reference requirements](techniques/document-grounding-and-reference-requirements.md) — A peripheral connection depends on a shared reference or isolation.
- [State hardware operating environment limits](techniques/state-hardware-operating-environment-limits.md) — A physical device has specified environmental limits.
- [Distinguish component tolerance from nominal rating](techniques/distinguish-component-tolerance-from-nominal-rating.md) — A parts specification includes tolerance or variation.
- [Document board test points and observation scope](techniques/document-board-test-points-and-observation-scope.md) — A hardware verification references a measurement location.

## Documentation practices: blender-assets

- [Distinguish linked and appended asset ownership](techniques/distinguish-linked-and-appended-asset-ownership.md) — A Blender project imports assets from another file.
- [Explain packed versus external asset dependencies](techniques/explain-packed-versus-external-asset-dependencies.md) — A scene references external files that may be packed.
- [Document asset library registration](techniques/document-asset-library-registration.md) — Reusable assets appear only in configured libraries.
- [Document asset catalog identifiers](techniques/document-asset-catalog-identifiers.md) — A library organizes assets into categories.
- [Describe asset preview generation](techniques/describe-asset-preview-generation.md) — An asset has a generated or custom preview.
- [Identify linked asset update expectations](techniques/identify-linked-asset-update-expectations.md) — External asset changes may affect dependent scenes.
- [Document asset library relocatability](techniques/document-asset-library-relocatability.md) — A scene's dependencies may use paths tied to one machine.
- [Explain editable versus evaluated geometry delivery](techniques/explain-editable-versus-evaluated-geometry-delivery.md) — A project distributes both editable scene data and evaluated outputs.
- [Name asset instantiation semantics](techniques/name-asset-instantiation-semantics.md) — A scene can use a reusable asset as an instance or local object.
- [Describe dependency collection for handoff](techniques/describe-dependency-collection-for-handoff.md) — A scene must be shared with all required referenced files.

## Documentation practices: game-export

- [Match export templates to engine revision](techniques/match-export-templates-to-engine-revision.md) — A game build requires engine-specific export templates.
- [Document export preset identity](techniques/document-export-preset-identity.md) — A game uses named export configurations.
- [Distinguish debug and release export behavior](techniques/distinguish-debug-and-release-export-behavior.md) — A game can be exported in debug or release form.
- [Separate game executable from resource pack](techniques/separate-game-executable-from-resource-pack.md) — A distribution includes executable and data artifacts.
- [Document export resource selection](techniques/document-export-resource-selection.md) — An export includes only selected project resources.
- [Explain export credential storage boundary](techniques/explain-export-credential-storage-boundary.md) — A platform export uses signing credentials or tokens.
- [Document headless export applicability](techniques/document-headless-export-applicability.md) — A game engine supports an export without an editor window.
- [Identify mod pack compatibility identity](techniques/identify-mod-pack-compatibility-identity.md) — A game accepts separate content packs or patches.
- [Document content pack loading order](techniques/document-content-pack-loading-order.md) — A game loads multiple content packs.
- [Separate exported game access from editor access](techniques/separate-exported-game-access-from-editor-access.md) — A reader may want to play rather than edit the project.

## Documentation practices: sqlite

- [Document the effective database journal mode](techniques/document-the-effective-database-journal-mode.md) — A database configuration requests a journal mode.
- [Identify database connection-local settings](techniques/identify-database-connection-local-settings.md) — Some database settings apply per connection.
- [Separate integrity and relationship validation](techniques/separate-integrity-and-relationship-validation.md) — A database integrity check does not cover every logical constraint.
- [Document transaction durability configuration](techniques/document-transaction-durability-configuration.md) — Database durability depends on effective synchronization settings.
- [Explain database schema inspection route](techniques/explain-database-schema-inspection-route.md) — Readers need to understand the actual stored schema.
- [Identify the actual database format version](techniques/identify-the-actual-database-format-version.md) — An application's persisted format evolves independently of its source release.
- [Document database read-only opening behavior](techniques/document-database-read-only-opening-behavior.md) — A tool opens an existing database for inspection.
- [Document database maintenance side effects](techniques/document-database-maintenance-side-effects.md) — A maintenance command changes physical storage or statistics.
- [Explain database lock diagnostic meaning](techniques/explain-database-lock-diagnostic-meaning.md) — A database operation encounters a lock or busy condition.
- [Name supported database attachment scope](techniques/name-supported-database-attachment-scope.md) — An application queries more than one database file.

## Documentation practices: postgresql

- [Distinguish logical dump from physical backup](techniques/distinguish-logical-dump-from-physical-backup.md) — A database offers multiple backup methods.
- [Document database-level versus cluster-level backup scope](techniques/document-database-level-versus-cluster-level-backup-scope.md) — A backup may omit global cluster objects.
- [Identify backup tool version compatibility](techniques/identify-backup-tool-version-compatibility.md) — A database dump utility may have version-specific compatibility.
- [Describe selected backup archive format](techniques/describe-selected-backup-archive-format.md) — A backup may be plain SQL or a format handled by a dedicated restore tool.
- [Document selective restore boundaries](techniques/document-selective-restore-boundaries.md) — A restore can target particular objects instead of an entire database.
- [Explain backup consistency scope](techniques/explain-backup-consistency-scope.md) — A backup is captured while other operations may occur.
- [Document point-in-time recovery inputs](techniques/document-point-in-time-recovery-inputs.md) — A recovery process relies on a base backup and retained logs.
- [Document backup restoration role requirements](techniques/document-backup-restoration-role-requirements.md) — A restore creates objects with ownership or privilege requirements.
- [Explain restore destination version isolation](techniques/explain-restore-destination-version-isolation.md) — A backup is restored into a separate database environment.
- [Distinguish replication from independent backup](techniques/distinguish-replication-from-independent-backup.md) — A database copies changes to another system.

## Documentation practices: git-workspaces

- [Explain shared Git metadata across worktrees](techniques/explain-shared-git-metadata-across-worktrees.md) — A repository uses several linked worktrees.
- [Document branch checkout exclusivity](techniques/document-branch-checkout-exclusivity.md) — A branch may already be checked out in another worktree.
- [Identify detached worktree purpose](techniques/identify-detached-worktree-purpose.md) — A worktree is used for inspection rather than ongoing development.
- [Describe safe worktree removal boundaries](techniques/describe-safe-worktree-removal-boundaries.md) — A linked working directory needs cleanup.
- [Document per-worktree configuration scope](techniques/document-per-worktree-configuration-scope.md) — A repository configures behavior differently in separate worktrees.
- [Document sparse checkout path coverage](techniques/document-sparse-checkout-path-coverage.md) — A partial working tree deliberately excludes tracked paths.
- [Distinguish sparse omission from missing tracked files](techniques/distinguish-sparse-omission-from-missing-tracked-files.md) — A tracked path is absent from a sparse working directory.
- [Identify linked worktree location assumptions](techniques/identify-linked-worktree-location-assumptions.md) — A script expects a conventional repository directory layout.
- [Explain locked worktree intent](techniques/explain-locked-worktree-intent.md) — A linked working directory may be temporarily unavailable.
- [Document worktree-specific uncommitted state](techniques/document-worktree-specific-uncommitted-state.md) — Several working directories may each contain pending edits.

## Documentation practices: git-dependencies

- [Document pinned submodule commit identity](techniques/document-pinned-submodule-commit-identity.md) — A repository includes a submodule dependency.
- [Explain recursive submodule initialization](techniques/explain-recursive-submodule-initialization.md) — A dependency contains further submodules.
- [Distinguish submodule checkout from source modification](techniques/distinguish-submodule-checkout-from-source-modification.md) — A reader opens a submodule at a recorded revision.
- [Document submodule URL resolution](techniques/document-submodule-url-resolution.md) — A submodule uses a relative or configured remote URL.
- [Document missing submodule content symptom](techniques/document-missing-submodule-content-symptom.md) — A normal clone lacks initialized dependency files.
- [Explain submodule update versus dependency upgrade](techniques/explain-submodule-update-versus-dependency-upgrade.md) — A command can initialize pinned content or intentionally change dependency selection.
- [Identify Git LFS pointer versus asset bytes](techniques/identify-git-lfs-pointer-versus-asset-bytes.md) — A tracked large asset may be represented by a pointer file.
- [Document large-object retrieval requirements](techniques/document-large-object-retrieval-requirements.md) — A checkout requires Git LFS or another object provider.
- [Explain partial large-asset checkout applicability](techniques/explain-partial-large-asset-checkout-applicability.md) — A reader needs only a subset of large assets.
- [Document external object retention limitations](techniques/document-external-object-retention-limitations.md) — A revision may reference externally stored large objects.

## Documentation practices: docs-publication

- [Distinguish documentation source and published site output](techniques/distinguish-documentation-source-and-published-site-output.md) — A repository builds a separate documentation website.
- [Document the selected documentation publication source](techniques/document-the-selected-documentation-publication-source.md) — A host can publish from different branches or folders.
- [Explain repository site base path](techniques/explain-repository-site-base-path.md) — A documentation website lives below a repository-specific URL prefix.
- [Distinguish preview site from public documentation](techniques/distinguish-preview-site-from-public-documentation.md) — A change is available in a preview environment before publication.
- [Identify static site generator processing boundary](techniques/identify-static-site-generator-processing-boundary.md) — A host transforms Markdown or other source files during publication.
- [Document the documentation site entry file](techniques/document-the-documentation-site-entry-file.md) — A host selects among possible landing files.
- [Explain documentation site custom domain identity](techniques/explain-documentation-site-custom-domain-identity.md) — A site has a custom domain separate from its repository URL.
- [Document published documentation redirect expectations](techniques/document-published-documentation-redirect-expectations.md) — A documentation URL changes during reorganization.
- [Separate source link fragments from site anchors](techniques/separate-source-link-fragments-from-site-anchors.md) — A site renderer can generate different heading identifiers.
- [Document documentation deployment failure location](techniques/document-documentation-deployment-failure-location.md) — A site build fails independently of product runtime.

## Documentation practices: repository-discovery

- [Align repository short description with actual purpose](techniques/align-repository-short-description-with-actual-purpose.md) — A hosting service displays a description outside the README.
- [Document the repository topic taxonomy](techniques/document-the-repository-topic-taxonomy.md) — A hosting service uses topics for discovery.
- [Distinguish social preview from product branding assets](techniques/distinguish-social-preview-from-product-branding-assets.md) — A repository has a link-preview image separate from in-page assets.
- [Document citation file discovery route](techniques/document-citation-file-discovery-route.md) — A host surfaces machine-readable citation metadata.
- [Identify repository website metadata destination](techniques/identify-repository-website-metadata-destination.md) — A host displays a website link outside the README.
- [Distinguish repository identity from owner profile](techniques/distinguish-repository-identity-from-owner-profile.md) — A project sits inside an organization or personal profile.
- [Document archived repository discovery context](techniques/document-archived-repository-discovery-context.md) — A host marks a repository as archived.
- [Document repository template designation](techniques/document-repository-template-designation.md) — A host offers a template creation route.
- [Distinguish repository fork identity from upstream identity](techniques/distinguish-repository-fork-identity-from-upstream-identity.md) — A repository is a fork or derivative workspace.
- [Document repository feature availability](techniques/document-repository-feature-availability.md) — A README routes users to host-specific repository features.

## Documentation practices: telemetry

- [Distinguish observability signal purposes](techniques/distinguish-observability-signal-purposes.md) — A product emits metrics, logs and traces.
- [Document telemetry resource identity](techniques/document-telemetry-resource-identity.md) — An observability backend receives data from several service instances.
- [Explain trace context propagation boundaries](techniques/explain-trace-context-propagation-boundaries.md) — A request crosses several services.
- [Distinguish instrumentation and telemetry export](techniques/distinguish-instrumentation-and-telemetry-export.md) — Code is instrumented independently of its configured destination.
- [Document telemetry transport and endpoint identity](techniques/document-telemetry-transport-and-endpoint-identity.md) — An exporter accepts multiple transport configurations.
- [Document trace sampling interpretation](techniques/document-trace-sampling-interpretation.md) — A trace pipeline retains only a subset of events.
- [Identify telemetry attribute redaction boundary](techniques/identify-telemetry-attribute-redaction-boundary.md) — An observability pipeline filters sensitive attributes.
- [Document telemetry delivery failure behavior](techniques/document-telemetry-delivery-failure-behavior.md) — An application can continue while its telemetry destination fails.
- [Explain trace span relationship semantics](techniques/explain-trace-span-relationship-semantics.md) — A trace depicts operations related by parentage or links.
- [Document correlation identifiers in reader support routes](techniques/document-correlation-identifiers-in-reader-support-routes.md) — A support workflow uses request or trace identifiers.

## Documentation practices: metrics

- [Distinguish counters from gauges in examples](techniques/distinguish-counters-from-gauges-in-examples.md) — A monitoring guide exposes values with different accumulation semantics.
- [Document histogram bucket interpretation](techniques/document-histogram-bucket-interpretation.md) — A latency metric exposes bucket counts.
- [Explain metric label cardinality boundaries](techniques/explain-metric-label-cardinality-boundaries.md) — A metric has labels whose value space affects resource usage.
- [Document metric reset behavior](techniques/document-metric-reset-behavior.md) — An accumulating metric can reset when its process restarts.
- [State the denominator of a derived error rate](techniques/state-the-denominator-of-a-derived-error-rate.md) — A dashboard computes a ratio from several metrics.
- [Distinguish absent and zero metric values](techniques/distinguish-absent-and-zero-metric-values.md) — A metrics query may return no series.
- [Name the metric aggregation window](techniques/name-the-metric-aggregation-window.md) — A dashboard reports time-dependent aggregates.
- [Document metric collection endpoint access](techniques/document-metric-collection-endpoint-access.md) — A metrics endpoint exposes operational data.
- [Document batch job completion freshness](techniques/document-batch-job-completion-freshness.md) — A scheduled job exposes an operational timestamp.
- [Distinguish alert condition from incident conclusion](techniques/distinguish-alert-condition-from-incident-conclusion.md) — A monitoring alert evaluates a threshold.

## Documentation practices: session-security

- [Document session idle and absolute lifetime](techniques/document-session-idle-and-absolute-lifetime.md) — A product uses time-limited authenticated sessions.
- [Explain logout invalidation scope](techniques/explain-logout-invalidation-scope.md) — A user can sign out of one or multiple sessions.
- [Document session renewal events](techniques/document-session-renewal-events.md) — A service replaces session identifiers during particular transitions.
- [Document simultaneous session policy](techniques/document-simultaneous-session-policy.md) — A service permits or restricts concurrent signed-in sessions.
- [Distinguish session cookie transport protections](techniques/distinguish-session-cookie-transport-protections.md) — A service relies on cookie-based authentication.
- [Document authentication state boundaries between origins](techniques/document-authentication-state-boundaries-between-origins.md) — A web product uses multiple origins or domains.
- [Explain role change and session refresh behavior](techniques/explain-role-change-and-session-refresh-behavior.md) — A user's privileges may change during an existing session.
- [Document session revocation evidence](techniques/document-session-revocation-evidence.md) — A user or administrator can revoke a session.
- [Separate authentication and resource authorization examples](techniques/separate-authentication-and-resource-authorization-examples.md) — A signed-in reader may lack permission for a resource.
- [Describe session recovery after credential changes](techniques/describe-session-recovery-after-credential-changes.md) — A product supports password or credential updates.

## Documentation practices: security-logging

- [Separate security event and application log purposes](techniques/separate-security-event-and-application-log-purposes.md) — A system produces logs for several audiences.
- [Document security log event schema](techniques/document-security-log-event-schema.md) — A security log is consumed by operators or tooling.
- [Document security event time basis](techniques/document-security-event-time-basis.md) — Security records may originate in different clocks or time zones.
- [Distinguish security event occurrence from ingestion time](techniques/distinguish-security-event-occurrence-from-ingestion-time.md) — A log collector receives events after their original occurrence.
- [Document audit log actor identity scope](techniques/document-audit-log-actor-identity-scope.md) — An audit record names an actor that may be a service or person.
- [Explain audit action outcome semantics](techniques/explain-audit-action-outcome-semantics.md) — An audit event may record an attempt rather than a completed change.
- [Document log retention and deletion scope](techniques/document-log-retention-and-deletion-scope.md) — Operational logs are kept for a configured duration.
- [Document log rotation and active file identity](techniques/document-log-rotation-and-active-file-identity.md) — A logging system rotates files during operation.
- [Explain logging failure observability](techniques/explain-logging-failure-observability.md) — An application may fail to persist or deliver a log.
- [Document log access role boundaries](techniques/document-log-access-role-boundaries.md) — Logs can expose sensitive operational context.

## Documentation practices: test-design

- [Document test fixture lifetime](techniques/document-test-fixture-lifetime.md) — A test suite reuses setup across tests.
- [Describe fixture teardown responsibility](techniques/describe-fixture-teardown-responsibility.md) — A test allocates resources that must be released.
- [Document test fixture dependency graph](techniques/document-test-fixture-dependency-graph.md) — Several fixtures depend on other setup components.
- [Explain parameterized case identity](techniques/explain-parameterized-case-identity.md) — One test definition expands into several cases.
- [Document test collection versus execution](techniques/document-test-collection-versus-execution.md) — A framework discovers tests before running them.
- [Explain expected-failure versus skipped tests](techniques/explain-expected-failure-versus-skipped-tests.md) — A suite marks known failures or inapplicable tests.
- [Document test marker selection](techniques/document-test-marker-selection.md) — A suite groups tests by task or cost.
- [Document test setup failure scope](techniques/document-test-setup-failure-scope.md) — A fixture setup fails before the test body runs.
- [Separate generated test inputs from fixture expectations](techniques/separate-generated-test-inputs-from-fixture-expectations.md) — A suite generates inputs dynamically.
- [Document test configuration override location](techniques/document-test-configuration-override-location.md) — A test suite can use command-line and stored configuration.

## Documentation practices: browser-testing

- [Document browser test project identity](techniques/document-browser-test-project-identity.md) — A browser test suite defines multiple named configurations.
- [Separate browser engine and branded browser channel](techniques/separate-browser-engine-and-branded-browser-channel.md) — A browser runner can target engines or specific browser channels.
- [Document device emulation scope](techniques/document-device-emulation-scope.md) — A browser test emulates device characteristics.
- [Document authenticated browser state reuse](techniques/document-authenticated-browser-state-reuse.md) — A test can load retained authentication state.
- [Distinguish browser setup project and reader journey](techniques/distinguish-browser-setup-project-and-reader-journey.md) — A test configuration runs setup dependencies before target tests.
- [Document browser trace capture conditions](techniques/document-browser-trace-capture-conditions.md) — A test retains traces only under selected conditions.
- [Distinguish retried success from first-attempt success](techniques/distinguish-retried-success-from-first-attempt-success.md) — A browser runner automatically retries failures.
- [Document browser context isolation](techniques/document-browser-context-isolation.md) — A browser test shares or isolates storage between cases.
- [Explain browser test base URL selection](techniques/explain-browser-test-base-url-selection.md) — A browser test uses relative navigation paths.
- [Document browser test artifact privacy](techniques/document-browser-test-artifact-privacy.md) — A trace or screenshot can include private test state.

## Documentation practices: dataset-processing

- [Distinguish dataset streaming from materialized loading](techniques/distinguish-dataset-streaming-from-materialized-loading.md) — A dataset is available through iterable or fully materialized access.
- [Document iterable dataset shuffle scope](techniques/document-iterable-dataset-shuffle-scope.md) — An iterable dataset uses bounded shuffling.
- [Identify dataset shard selection](techniques/identify-dataset-shard-selection.md) — A dataset is distributed as several shards.
- [Document dataset streaming resume state](techniques/document-dataset-streaming-resume-state.md) — A data pipeline can resume iteration from saved state.
- [Document dataset transform cache identity](techniques/document-dataset-transform-cache-identity.md) — A dataset library reuses cached transformation results.
- [Explain dataset cache invalidation conditions](techniques/explain-dataset-cache-invalidation-conditions.md) — A cached dataset may need regeneration when relevant inputs change.
- [Document batch transform cardinality](techniques/document-batch-transform-cardinality.md) — A data transformation consumes and emits batches.
- [Document dataset feature decoding boundary](techniques/document-dataset-feature-decoding-boundary.md) — A dataset stores raw values and may decode them on access.
- [Distinguish dataset cache footprint from source size](techniques/distinguish-dataset-cache-footprint-from-source-size.md) — Preparing a dataset may create additional local files.
- [Document dataset iteration order assumptions](techniques/document-dataset-iteration-order-assumptions.md) — A downstream example depends on sequence ordering.

## Documentation practices: ml-reproducibility

- [Document random seed coverage](techniques/document-random-seed-coverage.md) — A numerical example uses several random number generators.
- [Explain deterministic algorithm availability](techniques/explain-deterministic-algorithm-availability.md) — A framework can select deterministic implementations for some operations.
- [Distinguish deterministic execution from cross-platform equivalence](techniques/distinguish-deterministic-execution-from-cross-platform-equivalence.md) — A numerical run can be reproducible in one environment but differ across environments.
- [Document algorithm selection performance tradeoff](techniques/document-algorithm-selection-performance-tradeoff.md) — A framework chooses algorithms using runtime or benchmark settings.
- [Document worker randomness initialization](techniques/document-worker-randomness-initialization.md) — A data loader uses multiple workers.
- [Identify accelerator environment in reproducibility evidence](techniques/identify-accelerator-environment-in-reproducibility-evidence.md) — A numerical run executes on particular acceleration hardware and libraries.
- [Document mixed precision execution mode](techniques/document-mixed-precision-execution-mode.md) — A model run uses varying numeric precision.
- [Explain model training and evaluation mode boundary](techniques/explain-model-training-and-evaluation-mode-boundary.md) — A model has mode-dependent behavior.
- [Document model checkpoint resume coverage](techniques/document-model-checkpoint-resume-coverage.md) — A training checkpoint can contain more than model weights.
- [Document numeric backend configuration identity](techniques/document-numeric-backend-configuration-identity.md) — A result depends on selected numerical backend settings.

## Documentation practices: internationalization

- [Distinguish content language from formatting locale](techniques/distinguish-content-language-from-formatting-locale.md) — A product can display one language with another regional formatting preference.
- [Document language fallback order](techniques/document-language-fallback-order.md) — A requested translation may not exist.
- [Document text direction metadata](techniques/document-text-direction-metadata.md) — A product displays text with different writing directions.
- [Explain mixed-direction identifier display](techniques/explain-mixed-direction-identifier-display.md) — A localized document embeds identifiers from another writing direction.
- [Document locale-sensitive number formatting](techniques/document-locale-sensitive-number-formatting.md) — An example contains numbers formatted differently by locale.
- [Separate date-only and instant representations](techniques/separate-date-only-and-instant-representations.md) — A product handles calendar dates and timestamped events.
- [Document time-zone selection in reader examples](techniques/document-time-zone-selection-in-reader-examples.md) — A displayed timestamp depends on a time-zone setting.
- [Distinguish localized UI labels from stable configuration keys](techniques/distinguish-localized-ui-labels-from-stable-configuration-keys.md) — A reader changes settings through translated controls.
- [Document locale-aware sorting behavior](techniques/document-locale-aware-sorting-behavior.md) — A list is sorted using language-sensitive rules.
- [Explain localized plural or grammatical variation](techniques/explain-localized-plural-or-grammatical-variation.md) — A project produces dynamic translated messages.

## Documentation practices: backup-systems

- [Document backup repository identity](techniques/document-backup-repository-identity.md) — A tool manages several backup repositories.
- [Identify backup encryption recovery requirements](techniques/identify-backup-encryption-recovery-requirements.md) — A backup repository requires authorized decryption material.
- [Document snapshot selection dimensions](techniques/document-snapshot-selection-dimensions.md) — A backup repository contains snapshots from multiple sources.
- [Separate backup completion from source coverage](techniques/separate-backup-completion-from-source-coverage.md) — A backup command reports a saved snapshot.
- [Document incremental snapshot reference semantics](techniques/document-incremental-snapshot-reference-semantics.md) — Repeated backups reuse stored content.
- [Distinguish backup retention selection from storage reclamation](techniques/distinguish-backup-retention-selection-from-storage-reclamation.md) — A backup tool removes retained snapshots separately from unused data.
- [Document selective restore path mapping](techniques/document-selective-restore-path-mapping.md) — A backup tool can restore a subtree or selected file.
- [Distinguish backup repository integrity from restored application readiness](techniques/distinguish-backup-repository-integrity-from-restored-application-readiness.md) — A backup repository passes an internal check.
- [Document snapshot comparison route](techniques/document-snapshot-comparison-route.md) — A backup repository retains successive snapshots.

## v0.1.4 specialist research expansion

### node packages

- [Map public package subpath imports](techniques/map-public-package-subpath-imports.md) — List supported import specifiers beside their purpose; avoid exposing internal disk paths.
- [Explain conditional module entry resolution](techniques/explain-conditional-module-entry-resolution.md) — Give separate ESM and CommonJS snippets and name the selected condition.
- [Document module type interpretation boundary](techniques/document-module-type-interpretation-boundary.md) — Identify the package type and exceptions for .mjs and .cjs files.
- [Explain private package import mappings](techniques/explain-private-package-import-mappings.md) — Show the internal alias and its scope separately from the external package API.
- [Document dual package state separation](techniques/document-dual-package-state-separation.md) — State whether mixed loading shares state and show the supported integration pattern.
- [Document package self-reference scope](techniques/document-package-self-reference-scope.md) — Show where self-reference is supported and which export map governs it.

### npm distribution

- [Document peer dependency responsibility](techniques/document-peer-dependency-responsibility.md) — Name the host package and supported range separately from the plugin installation.
- [Document optional peer absence behavior](techniques/document-optional-peer-absence-behavior.md) — Identify which operations work without the peer and which need it.
- [Document package distribution allowlist](techniques/document-package-distribution-allowlist.md) — Describe which generated files and assets are included; link the manifest rule.
- [Document dependency override ownership](techniques/document-dependency-override-ownership.md) — Show where the consuming root declares the override and when to remove it.
- [Explain publish access versus package naming](techniques/explain-publish-access-versus-package-naming.md) — State registry visibility and the intended publish access separately from the scope name.
- [Document package install lifecycle execution](techniques/document-package-install-lifecycle-execution.md) — Name scripts that execute during installation and what the package needs from the host.

### dotnet deployment

- [Distinguish bundled and host-provided dotnet runtime](techniques/distinguish-bundled-and-host-provided-dotnet-runtime.md) — State whether each artifact requires a separately installed runtime.
- [Document runtime identifier per distribution artifact](techniques/document-runtime-identifier-per-distribution-artifact.md) — Map each file to the runtime identifier, OS and architecture.
- [Distinguish apphost executable from portable dll launch](techniques/distinguish-apphost-executable-from-portable-dll-launch.md) — Give the supported launch command for each distributed form.
- [Document native AOT compatibility exclusions](techniques/document-native-aot-compatibility-exclusions.md) — Name unsupported or modified functionality and link the managed alternative.
- [Document trimming-sensitive application features](techniques/document-trimming-sensitive-application-features.md) — Identify the functionality validated with trimming and route incompatible use to an untrimmed build.
- [Document single-file extraction assumptions](techniques/document-single-file-extraction-assumptions.md) — Describe whether the chosen build extracts native components and which environment matters.

### cmake build

- [Pair configure and build preset identities](techniques/pair-configure-and-build-preset-identities.md) — Show the configure preset and corresponding build preset as a pair.
- [Separate shared presets from private build overrides](techniques/separate-shared-presets-from-private-build-overrides.md) — Point to the shared preset and the local override file separately.
- [Document single versus multi configuration selection](techniques/document-single-versus-multi-configuration-selection.md) — Name the generator and where Debug or Release is selected.
- [Document out of source build directory identity](techniques/document-out-of-source-build-directory-identity.md) — Give each supported configuration its own build directory and name it in subsequent commands.
- [Distinguish CMake preset inheritance from runnable presets](techniques/distinguish-cmake-preset-inheritance-from-runnable-presets.md) — List only runnable presets as commands and describe hidden bases as maintainer details.
- [Document test preset association](techniques/document-test-preset-association.md) — Pair the test preset with the matching configure preset and required build step.

### cmake cross

- [Distinguish build host from compilation target](techniques/distinguish-build-host-from-compilation-target.md) — Name the host and target independently and identify where tests can execute.
- [Document cross compilation toolchain selection](techniques/document-cross-compilation-toolchain-selection.md) — Link the target toolchain file and show how it is selected on initial configuration.
- [Separate host utilities from target binaries](techniques/separate-host-utilities-from-target-binaries.md) — Identify which utilities are compiled for the host and which files are deployed to the target.
- [Document cross build staging versus runtime install paths](techniques/document-cross-build-staging-versus-runtime-install-paths.md) — Label host staging and target runtime destinations separately.

### gradle build

- [Document build wrapper bootstrap dependency](techniques/document-build-wrapper-bootstrap-dependency.md) — Show the wrapper invocation and initial distribution retrieval requirement.
- [Document wrapper distribution integrity reference](techniques/document-wrapper-distribution-integrity-reference.md) — Point to the wrapper properties and checksum when configured.
- [Distinguish wrapper runtime from application java target](techniques/distinguish-wrapper-runtime-from-application-java-target.md) — Name the JVM needed to start Gradle separately from the application target.
- [Document wrapper distribution flavor selection](techniques/document-wrapper-distribution-flavor-selection.md) — Explain which distribution flavor the project chooses and whether sources are needed.

### gradle cache

- [Distinguish cached configuration from cached task outputs](techniques/distinguish-cached-configuration-from-cached-task-outputs.md) — Name the cache reported and what stage it avoids.
- [Document configuration cache invalidation inputs](techniques/document-configuration-cache-invalidation-inputs.md) — Identify important configuration inputs and how to recognize invalidation.
- [Document configuration cache compatibility boundary](techniques/document-configuration-cache-compatibility-boundary.md) — State which tasks support the cache and give a normal uncached route.

### gradle dependencies

- [Document dependency lock coverage by configuration](techniques/document-dependency-lock-coverage-by-configuration.md) — List the configurations covered by locks and the deliberate exclusions.
- [Separate intentional lock refresh from ordinary build](techniques/separate-intentional-lock-refresh-from-ordinary-build.md) — Give a dedicated update route and describe the expected lock diff.
- [Document missing lock state failure interpretation](techniques/document-missing-lock-state-failure-interpretation.md) — Explain where valid lock state belongs and how maintainers repair it.

### compose networking

- [Separate container service name from host address](techniques/separate-container-service-name-from-host-address.md) — Give a host-side address and a service-to-service address as separate examples.
- [Document published versus container port mapping](techniques/document-published-versus-container-port-mapping.md) — Label both sides of the mapping and where each is used.
- [Document compose project identity isolation](techniques/document-compose-project-identity-isolation.md) — State how a distinct project name scopes generated resources and which names are fixed.
- [Document replacement container address stability](techniques/document-replacement-container-address-stability.md) — Use the stable service name and describe reconnection expectations.
- [Document network membership as connectivity prerequisite](techniques/document-network-membership-as-connectivity-prerequisite.md) — Map communicating services to their common network and identify intentionally isolated services.

### compose storage

- [Distinguish host bind mount from managed volume](techniques/distinguish-host-bind-mount-from-managed-volume.md) — Name each mount type, source, destination and data ownership.
- [Document externally managed compose volume requirement](techniques/document-externally-managed-compose-volume-requirement.md) — Name the required external volume and explain who creates it.
- [Document explicit volume name across project copies](techniques/document-explicit-volume-name-across-project-copies.md) — Call out each fixed volume name and whether shared use is intended.

### compose profiles

- [Document profile dependent service activation](techniques/document-profile-dependent-service-activation.md) — List which services start in the default route and which profile adds optional ones.
- [Explain targeted profiled service activation](techniques/explain-targeted-profiled-service-activation.md) — Distinguish explicitly targeting a service from enabling its full profile.
- [Document combined profile activation](techniques/document-combined-profile-activation.md) — Show the required profile combination and the services it is intended to activate.

### kubernetes storage

- [Document volume access mode implications](techniques/document-volume-access-mode-implications.md) — Name the access mode and the supported workload placement pattern.
- [Document storage reclaim policy before teardown](techniques/document-storage-reclaim-policy-before-teardown.md) — State the reclaim behavior for the actual storage class before giving cleanup steps.
- [Distinguish claim identity from bound storage identity](techniques/distinguish-claim-identity-from-bound-storage-identity.md) — Show how the namespaced claim maps to the bound volume and its storage provider.
- [Document storage class selection behavior](techniques/document-storage-class-selection-behavior.md) — Name the class expected by the example and whether default selection is intentional.
- [Document delayed volume binding symptom](techniques/document-delayed-volume-binding-symptom.md) — Explain the dependency on scheduling and the expected transition after a consumer exists.

### kubernetes services

- [Document service exposure type and reachability](techniques/document-service-exposure-type-and-reachability.md) — Name the exposure type and give the expected connection origin.
- [Document service selector to workload relationship](techniques/document-service-selector-to-workload-relationship.md) — Show the relevant selector and matching workload labels.
- [Document service port versus target port](techniques/document-service-port-versus-target-port.md) — Label the exposed service port and backend target port separately.
- [Explain selectorless service backend ownership](techniques/explain-selectorless-service-backend-ownership.md) — Identify the component responsible for creating or maintaining the backend records.

### kubernetes policy

- [Document network policy enforcement prerequisite](techniques/document-network-policy-enforcement-prerequisite.md) — Name the supported enforcing network plugin or environment and a negative connectivity test.
- [Distinguish ingress and egress isolation](techniques/distinguish-ingress-and-egress-isolation.md) — State which traffic direction is isolated and the required peer rules.
- [Document additive network policy allowances](techniques/document-additive-network-policy-allowances.md) — Show the combined permitted connections rather than a last-rule-wins order.

### django production

- [Separate collected static files from uploaded media](techniques/separate-collected-static-files-from-uploaded-media.md) — Document the separate roots, collection operation and data preservation expectations.
- [Document production settings validation invocation](techniques/document-production-settings-validation-invocation.md) — Give the deployment check with the actual settings selection and explain its scope.
- [Document permitted host name configuration](techniques/document-permitted-host-name-configuration.md) — List the intended hostnames and where operators configure them.
- [Document uploaded content serving boundary](techniques/document-uploaded-content-serving-boundary.md) — Explain that uploaded content is untrusted and route serving to the supported non-executing storage path.
- [Document production email delivery substitution](techniques/document-production-email-delivery-substitution.md) — Name the development and production delivery paths and give a test-recipient check.

### orm sessions

- [Document ORM session ownership per operation](techniques/document-orm-session-ownership-per-operation.md) — Show the lifecycle boundary and which function or context owns the session.
- [Distinguish ORM flush from committed persistence](techniques/distinguish-orm-flush-from-committed-persistence.md) — Explain the difference between sending statements and committing the transaction.
- [Document expired ORM state after commit](techniques/document-expired-orm-state-after-commit.md) — Explain the selected expiration configuration and how consumers receive stable values.
- [Document detached object access boundary](techniques/document-detached-object-access-boundary.md) — Name which values are loaded before detachment and the supported access route.
- [Document transaction rollback after failed flush](techniques/document-transaction-rollback-after-failed-flush.md) — Show the required rollback or session disposal before a new unit of work.

### helm charts

- [Distinguish chart version from application version](techniques/distinguish-chart-version-from-application-version.md) — Show both version identities and how the deployed image is selected.
- [Document chart values schema validation route](techniques/document-chart-values-schema-validation-route.md) — Link the schema and show a harmless local values validation route.
- [Document chart dependency version identity](techniques/document-chart-dependency-version-identity.md) — Link the dependency declaration and lock information when present.
- [Document chart global value visibility](techniques/document-chart-global-value-visibility.md) — Distinguish parent-only, subchart and global settings in the customization guide.
- [Distinguish chart release notes from persistent docs](techniques/distinguish-chart-release-notes-from-persistent-docs.md) — Keep immediate next actions in the notes and link enduring setup and recovery instructions.

### ansible inventory

- [Document inventory host alias versus connection address](techniques/document-inventory-host-alias-versus-connection-address.md) — Show inventory identity and connection destination in a fictional example.
- [Document inventory group membership targeting](techniques/document-inventory-group-membership-targeting.md) — Link the group definitions and show a list-hosts preview before execution.
- [Document multiple inventory source loading order](techniques/document-multiple-inventory-source-loading-order.md) — Name the intended source order and show how to inspect the merged result.
- [Distinguish static inventory from dynamic discovery](techniques/distinguish-static-inventory-from-dynamic-discovery.md) — Label each route and the credentials or environment needed for dynamic discovery.

### ansible variables

- [Distinguish role defaults from role internal variables](techniques/distinguish-role-defaults-from-role-internal-variables.md) — Document user-facing defaults and separately identify role-controlled values.
- [Document host versus group variable specificity](techniques/document-host-versus-group-variable-specificity.md) — Show the intended host-specific value and how to inspect effective configuration.
- [Document extra variable override scope](techniques/document-extra-variable-override-scope.md) — Label command-line overrides as invocation-specific and document the durable alternative.

### oidc deployment

- [Distinguish token issuance permission from cloud authorization](techniques/distinguish-token-issuance-permission-from-cloud-authorization.md) — Document the CI token permission and the separate provider trust and resource permissions.
- [Document federated identity subject boundary](techniques/document-federated-identity-subject-boundary.md) — Name the approved repository, ref or environment represented in the trust rule.
- [Document identity token audience agreement](techniques/document-identity-token-audience-agreement.md) — State the audience the integration requests and the value accepted by the trust configuration.
- [Document federated credential lifetime boundary](techniques/document-federated-credential-lifetime-boundary.md) — State when the job obtains temporary credentials and how long-running tasks renew them if supported.

## v0.1.5 protocol and data research expansion

### http validation

- [Document entity validator reuse in conditional reads](techniques/document-entity-validator-reuse-in-conditional-reads.md) — Show capturing the validator and sending it on a subsequent read of the same representation.
- [Explain optimistic write precondition recovery](techniques/explain-optimistic-write-precondition-recovery.md) — Show the version-aware write and the recovery route for a failed precondition.
- [Distinguish weak and strong resource validators](techniques/distinguish-weak-and-strong-resource-validators.md) — State which validator is suitable for representation comparison and which operations require stronger identity.
- [Document response without a representation body](techniques/document-response-without-a-representation-body.md) — Describe when clients retain previously stored data instead of decoding a new body.

### http caching

- [Distinguish response storage prohibition from mandatory revalidation](techniques/distinguish-response-storage-prohibition-from-mandatory-revalidation.md) — Explain whether the documented response may be stored and when it must be validated.
- [Document shared versus private cache reuse](techniques/document-shared-versus-private-cache-reuse.md) — Identify which response classes are eligible for shared reuse and which are private.
- [Document cache age versus representation freshness](techniques/document-cache-age-versus-representation-freshness.md) — Explain the freshness lifetime and age information available from the actual caching layer.
- [Document immutable asset URL strategy](techniques/document-immutable-asset-url-strategy.md) — Explain how a content change changes the asset reference and how HTML discovers it.

### http negotiation

- [Document requested versus actual representation type](techniques/document-requested-versus-actual-representation-type.md) — Pair each supported request media preference with the actual response content type.
- [Document cache variation by request headers](techniques/document-cache-variation-by-request-headers.md) — Name the request headers that influence the response and how the service declares variation.
- [Document unsupported representation negotiation behavior](techniques/document-unsupported-representation-negotiation-behavior.md) — Give an unsupported preference example and document the actual fallback or error behavior.

### http ranges

- [Document byte range support discovery](techniques/document-byte-range-support-discovery.md) — Show how the service advertises range support and give a small bounded request.
- [Distinguish requested and returned byte ranges](techniques/distinguish-requested-and-returned-byte-ranges.md) — Show how to interpret returned interval and total length before assembling data.
- [Document resume behavior when resource changes](techniques/document-resume-behavior-when-resource-changes.md) — Describe the validator-aware resume condition and full-download fallback.

### browser cross origin

- [Distinguish browser origin policy failure from server rejection](techniques/distinguish-browser-origin-policy-failure-from-server-rejection.md) — Show the browser diagnostic route and explain why a server-only test is insufficient.
- [Document browser preflight request expectations](techniques/document-browser-preflight-request-expectations.md) — Name the expected preflight and its relationship to the following request.
- [Document readable cross-origin response headers](techniques/document-readable-cross-origin-response-headers.md) — Identify which additional response headers the API exposes to the browser.

### protobuf schema

- [Document stable wire field number identity](techniques/document-stable-wire-field-number-identity.md) — Explain why the existing wire number is part of the compatibility contract.
- [Document reservation of removed schema fields](techniques/document-reservation-of-removed-schema-fields.md) — Record reserved field numbers and names and their purpose in the migration guide.
- [Distinguish absent from default-valued scalar fields](techniques/distinguish-absent-from-default-valued-scalar-fields.md) — Name the field presence semantics and give both payload cases.
- [Document mutually exclusive message alternatives](techniques/document-mutually-exclusive-message-alternatives.md) — Show each valid alternative and describe the actual replacement or selection behavior.
- [Document unknown field preservation boundary](techniques/document-unknown-field-preservation-boundary.md) — State which supported transformations preserve unknown fields and which have not been established.
- [Document schema compiler versus runtime compatibility](techniques/document-schema-compiler-versus-runtime-compatibility.md) — Identify the supported compiler/runtime pairing and regeneration route.

### grpc contracts

- [Distinguish transport success from RPC application status](techniques/distinguish-transport-success-from-rpc-application-status.md) — Show how the chosen client reports final RPC status and a representative failure.
- [Document retry level for RPC failures](techniques/document-retry-level-for-rpc-failures.md) — Map representative statuses to call retry, workflow restart or explicit repair as appropriate.
- [Document RPC error detail compatibility](techniques/document-rpc-error-detail-compatibility.md) — Identify the supported detail schema and how to obtain it in the example client.

### grpc lifecycle

- [Document caller deadline budget](techniques/document-caller-deadline-budget.md) — Show where a client sets a bounded deadline and what timeout means for the operation.
- [Document downstream deadline propagation scope](techniques/document-downstream-deadline-propagation-scope.md) — State which supported client/server bindings propagate deadlines and where explicit handling is needed.
- [Document cancellation versus rollback guarantee](techniques/document-cancellation-versus-rollback-guarantee.md) — Describe what cancellation stops and what effects require separate recovery.

### graphql operations

- [Separate GraphQL operation document from variable payload](techniques/separate-graphql-operation-document-from-variable-payload.md) — Show a named operation and its variables as separate copyable blocks.
- [Document GraphQL response shape from selection set](techniques/document-graphql-response-shape-from-selection-set.md) — Match the example response to its exact selected fields and nesting.
- [Document GraphQL alias response key mapping](techniques/document-graphql-alias-response-key-mapping.md) — Show aliases and identify the matching response keys.
- [Document GraphQL fragment applicability](techniques/document-graphql-fragment-applicability.md) — Name the fragment type condition and include a matching and nonmatching fixture.

### graphql mutations

- [Document multi-field mutation partial-effect boundary](techniques/document-multi-field-mutation-partial-effect-boundary.md) — State whether the implementation provides additional atomicity and document recovery if an earlier effect remains.
- [Document mutation return selection as confirmation](techniques/document-mutation-return-selection-as-confirmation.md) — Select a stable identifier and the relevant changed value in the mutation response.

### rabbitmq delivery

- [Separate broker publish confirmation from consumer processing completion](techniques/separate-broker-publish-confirmation-from-consumer-processing-completion.md) — Show the publish confirmation and separate application completion evidence.
- [Document consumer acknowledgement timing boundary](techniques/document-consumer-acknowledgement-timing-boundary.md) — State when the consumer acknowledges and what happens if it stops beforehand.
- [Document acknowledgement delivery tag scope](techniques/document-acknowledgement-delivery-tag-scope.md) — Name the channel ownership rule in the example and avoid presenting tags as durable message IDs.
- [Document consumer prefetch as in-flight work bound](techniques/document-consumer-prefetch-as-in-flight-work-bound.md) — Explain the selected prefetch scope and its intended effect on unacknowledged work.
- [Document unroutable publish versus confirmed receipt](techniques/document-unroutable-publish-versus-confirmed-receipt.md) — Explain the routing-return behavior configured by the example and how it is checked.

### rabbitmq dead letter

- [Document dead letter routing destination](techniques/document-dead-letter-routing-destination.md) — Map the originating queue to its dead letter destination and routing rule.
- [Document dead letter reason inspection](techniques/document-dead-letter-reason-inspection.md) — Show how to inspect the broker-provided reason metadata and its limits.

### kafka consumers

- [Document consumer group as independent progress identity](techniques/document-consumer-group-as-independent-progress-identity.md) — Name the group used by each example and its effect on stored progress.
- [Distinguish consumer current position from committed offset](techniques/distinguish-consumer-current-position-from-committed-offset.md) — Show both positions and describe which one is used for recovery.
- [Document missing committed offset initial behavior](techniques/document-missing-committed-offset-initial-behavior.md) — State the configured reset behavior and use an isolated group in the example.
- [Document partition reassignment lifecycle](techniques/document-partition-reassignment-lifecycle.md) — Describe the reassignment callbacks and state cleanup expected by the application.
- [Document offset seek scope as controlled replay](techniques/document-offset-seek-scope-as-controlled-replay.md) — Separate position adjustment from explicit progress commit and use a disposable group.

### redis expiration

- [Document remaining key lifetime inspection](techniques/document-remaining-key-lifetime-inspection.md) — Show how to inspect the remaining lifetime of a disposable key.
- [Document key replacement effect on expiration](techniques/document-key-replacement-effect-on-expiration.md) — Name the write form used and whether expiration is preserved or reset.
- [Distinguish persistent key from absent key in lifetime results](techniques/distinguish-persistent-key-from-absent-key-in-lifetime-results.md) — Document the distinct results and their recovery meaning.

### redis eviction

- [Distinguish expiration from memory-pressure eviction](techniques/distinguish-expiration-from-memory-pressure-eviction.md) — Describe expiration and memory-pressure removal as separate mechanisms.
- [Document cache capacity refusal behavior](techniques/document-cache-capacity-refusal-behavior.md) — State the configured policy and the supported response to capacity errors.
- [Document eligibility boundary for memory eviction](techniques/document-eligibility-boundary-for-memory-eviction.md) — Name the eligible key class for the actual policy and separate it from persistent storage guarantees.

### redis persistence

- [Document snapshot and append-log persistence artifacts](techniques/document-snapshot-and-append-log-persistence-artifacts.md) — Identify the enabled mechanism and its artifact locations using the actual deployment configuration.
- [Document configured data-loss window assumption](techniques/document-configured-data-loss-window-assumption.md) — State the configured synchronization policy and its failure-model limits.
- [Document startup persistence source selection](techniques/document-startup-persistence-source-selection.md) — Name which configured artifact is used during startup and how recovery is checked.

### parquet datasets

- [Document directory partition key derivation](techniques/document-directory-partition-key-derivation.md) — Show dataset-root reading and how partition keys are derived from the directory structure.
- [Document partition schema interpretation](techniques/document-partition-schema-interpretation.md) — Declare the partition schema where inference would be ambiguous.
- [Document consolidated dataset metadata identity](techniques/document-consolidated-dataset-metadata-identity.md) — Label summary metadata separately from the data files and describe its scope.

### parquet files

- [Distinguish Parquet row group from complete file](techniques/distinguish-parquet-row-group-from-complete-file.md) — State whether an example reads one group or the entire file and how row count is checked.
- [Document selected-column projection coverage](techniques/document-selected-column-projection-coverage.md) — List projected fields and label the example's validation scope.
- [Document physical versus logical data type interpretation](techniques/document-physical-versus-logical-data-type-interpretation.md) — Show the logical field type alongside any relevant physical representation.

### jupyter reproduction

- [Document notebook kernel identity separately from server environment](techniques/document-notebook-kernel-identity-separately-from-server-environment.md) — Name the kernel and give a simple runtime identity check inside the notebook.
- [Document fresh kernel execution as notebook witness](techniques/document-fresh-kernel-execution-as-notebook-witness.md) — Specify a fresh kernel execution route and its expected final artifact.
- [Document notebook execution working directory](techniques/document-notebook-execution-working-directory.md) — Name the required execution directory and give a fixture path check.
- [Document notebook execution failure policy](techniques/document-notebook-execution-failure-policy.md) — State whether execution stops on errors and how intentionally failing cells are identified.
- [Document saved widget state versus live interactivity](techniques/document-saved-widget-state-versus-live-interactivity.md) — Label the capabilities of the saved display and the live route.

### jupyter trust

- [Document notebook output trust boundary](techniques/document-notebook-output-trust-boundary.md) — Explain the trust distinction and provide a review-first path rather than blanket trust instructions.
- [Separate notebook source review from execution authorization](techniques/separate-notebook-source-review-from-execution-authorization.md) — Tell users how to inspect cells and dependencies before running them in the intended environment.

## v0.1.6 authoring, distribution and licensing research expansion

### markdown authoring

- [Preserve inbound section links when renaming headings](techniques/preserve-inbound-section-links-when-renaming-headings.md) — Identify relied-on fragments and retain an intentional compatible anchor when supported.
- [Document duplicate heading anchor disambiguation](techniques/document-duplicate-heading-anchor-disambiguation.md) — Use distinctive headings or inspect the actual generated disambiguated fragment.
- [Fence literal Markdown syntax examples](techniques/fence-literal-markdown-syntax-examples.md) — Choose a fence longer than any literal fence inside the example or use an appropriate alternate fence.
- [Escape literal table delimiter in inline content](techniques/escape-literal-table-delimiter-in-inline-content.md) — Escape or replace the delimiter in a renderer-compatible way; move complex expressions out of the table.
- [Separate document line wrapping from intentional rendered breaks](techniques/separate-document-line-wrapping-from-intentional-rendered-breaks.md) — Use paragraphs for separate ideas and intentional line-break syntax only where needed.
- [Document renderer-specific link syntax fallback](techniques/document-renderer-specific-link-syntax-fallback.md) — Use portable explicit links for critical destinations or provide a verified fallback.
- [Label static checklist state versus live tracking](techniques/label-static-checklist-state-versus-live-tracking.md) — Use the checklist for a defined snapshot or link the live issue that owns status.
- [Use footnotes for nonblocking reference detail](techniques/use-footnotes-for-nonblocking-reference-detail.md) — Place nonessential supporting context in a linked note; retain critical conditions inline.

### github diagrams

- [Check diagram renderer version before using advanced syntax](techniques/check-diagram-renderer-version-before-using-advanced-syntax.md) — Test the actual host's supported renderer and simplify unsupported constructs.
- [Distinguish inline diagram source from generated image artifact](techniques/distinguish-inline-diagram-source-from-generated-image-artifact.md) — Identify the authoritative diagram source and the route that regenerates the visual.

### sphinx autodoc

- [Document API reference import side effects during docs build](techniques/document-api-reference-import-side-effects-during-docs-build.md) — Identify import-time prerequisites and keep the safe documentation build route explicit.
- [Document mocked import coverage in generated API reference](techniques/document-mocked-import-coverage-in-generated-api-reference.md) — Name mocked imports and distinguish documentation generation from integration testing.
- [Distinguish generated reference signature from stable public signature](techniques/distinguish-generated-reference-signature-from-stable-public-signature.md) — Compare displayed signature with the public callable contract and explain any override.

### sphinx links

- [Document external documentation inventory version](techniques/document-external-documentation-inventory-version.md) — Pin or identify the intended external docs version used by the inventory.
- [Disambiguate local and external reference targets](techniques/disambiguate-local-and-external-reference-targets.md) — Qualify the intended target and label the dependency when linking across projects.
- [Document offline cross-reference inventory dependency](techniques/document-offline-cross-reference-inventory-dependency.md) — Name the dependency and any maintained local inventory route.

### mkdocs navigation

- [Distinguish site navigation omission from file absence](techniques/distinguish-site-navigation-omission-from-file-absence.md) — Explain whether pages outside the tree are built and identify how they are reached.
- [Map docs edit link to source revision and path](techniques/map-docs-edit-link-to-source-revision-and-path.md) — Configure the intended source route and verify the edit destination for a representative page.
- [Document strict docs build warning scope](techniques/document-strict-docs-build-warning-scope.md) — Show the strict build invocation and which warning families the project checks.
- [Document documentation plugin ordering dependency](techniques/document-documentation-plugin-ordering-dependency.md) — Identify only order dependencies that affect the published result.

### docusaurus versioning

- [Document unreleased docs source versus released snapshot](techniques/document-unreleased-docs-source-versus-released-snapshot.md) — Map current development sources and version snapshots to their published routes.
- [Document version-specific sidebar snapshot](techniques/document-version-specific-sidebar-snapshot.md) — Identify the sidebar configuration for each maintained release.
- [Document documentation version retirement effects](techniques/document-documentation-version-retirement-effects.md) — State the archived access route and redirect plan for a removed version if supported.

### readthedocs versioning

- [Document default documentation redirect selection](techniques/document-default-documentation-redirect-selection.md) — State which version alias the root currently selects and offer explicit version links.
- [Distinguish hidden documentation version from inaccessible version](techniques/distinguish-hidden-documentation-version-from-inaccessible-version.md) — Label navigation visibility separately from access restrictions.
- [Document source ref to hosted version slug mapping](techniques/document-source-ref-to-hosted-version-slug-mapping.md) — Map the source ref to its published version slug.

### readthedocs build

- [Document hosted documentation builder image identity](techniques/document-hosted-documentation-builder-image-identity.md) — Link the host build configuration and name its intended base image.
- [Document hosted docs dependency installation inputs](techniques/document-hosted-docs-dependency-installation-inputs.md) — Identify the exact docs requirements or environment file used by the host.
- [Document hosted documentation job override scope](techniques/document-hosted-documentation-job-override-scope.md) — Name customized jobs and what built-in behavior they replace.

### rustdoc hosting

- [Document hosted API reference target selection](techniques/document-hosted-api-reference-target-selection.md) — Name the default documentation target and show how to choose another supported target.
- [Document hosted reference feature set](techniques/document-hosted-reference-feature-set.md) — State the feature configuration used to produce the reference and connect examples to required features.
- [Document hosted reference build failure route](techniques/document-hosted-reference-build-failure-route.md) — Link the hosted build status and a version-matched local generation alternative.

### maven dependencies

- [Distinguish Maven dependency declaration from version management](techniques/distinguish-maven-dependency-declaration-from-version-management.md) — Show the separate dependency declaration that activates a managed version.
- [Document Maven BOM import usage](techniques/document-maven-bom-import-usage.md) — Provide the management import example and separate library dependencies.
- [Document dependency scope effects on runtime classpath](techniques/document-dependency-scope-effects-on-runtime-classpath.md) — Name the relevant scope and which environment supplies a dependency.
- [Document dependency mediation conflict route](techniques/document-dependency-mediation-conflict-route.md) — Show how to inspect the selected version and why an explicit management entry is needed when applicable.
- [Document optional transitive dependency consumer action](techniques/document-optional-transitive-dependency-consumer-action.md) — Name the optional integration and the direct declaration required when using it.
- [Document targeted dependency exclusion scope](techniques/document-targeted-dependency-exclusion-scope.md) — Show the exclusion on its specific parent dependency and inspect other paths separately.

### composer platform

- [Document PHP extension prerequisites as platform requirements](techniques/document-php-extension-prerequisites-as-platform-requirements.md) — List required extensions with the supported PHP version and the route for checking them.
- [Distinguish simulated Composer platform from actual interpreter](techniques/distinguish-simulated-composer-platform-from-actual-interpreter.md) — Describe the modeled target and the separate real platform check.
- [Document PHP CLI versus web process extension availability](techniques/document-php-cli-versus-web-process-extension-availability.md) — Give a safe verification route for each actual execution context.

### composer autoload

- [Distinguish production and development autoload mappings](techniques/distinguish-production-and-development-autoload-mappings.md) — Label which namespaces are available under normal and no-dev installs.
- [Document autoload regeneration after mapping change](techniques/document-autoload-regeneration-after-mapping-change.md) — Show the maintained regeneration command and a small class-resolution check.
- [Document authoritative classmap discovery limitation](techniques/document-authoritative-classmap-discovery-limitation.md) — State whether dynamic class discovery is supported and when classmap regeneration is required.

### conda environments

- [Separate portable environment specification from exact platform export](techniques/separate-portable-environment-specification-from-exact-platform-export.md) — Offer the portable environment description separately from a platform-bound explicit export.
- [Document environment activation identity in examples](techniques/document-environment-activation-identity-in-examples.md) — Name the intended environment and include a small interpreter or package identity check.
- [Document requested environment dependencies versus resolved inventory](techniques/document-requested-environment-dependencies-versus-resolved-inventory.md) — Label the maintained direct requirements separately from the solved inventory.

### nix flakes

- [Document flake output selection by system and attribute](techniques/document-flake-output-selection-by-system-and-attribute.md) — Name the supported system and exact output attribute for each entry point.
- [Document input following as shared dependency identity](techniques/document-input-following-as-shared-dependency-identity.md) — Identify intentionally shared input relationships and where they are recorded.
- [Distinguish development shell from installed artifact](techniques/distinguish-development-shell-from-installed-artifact.md) — Document separate environment entry and package build routes.
- [Document flake input lock revision inspection](techniques/document-flake-input-lock-revision-inspection.md) — Link the lock and show how to inspect the exact input identity used for a build.

### android distribution

- [Distinguish Android app bundle from directly installable APK](techniques/distinguish-android-app-bundle-from-directly-installable-apk.md) — Label store upload artifacts and direct installation artifacts separately.
- [Document Android build variant to artifact relationship](techniques/document-android-build-variant-to-artifact-relationship.md) — Map supported variant names to their intended environment and output location.
- [Document Android install update compatibility identity](techniques/document-android-install-update-compatibility-identity.md) — State the application identity, signing expectations and whether a fresh test install is required.

### android manifest

- [Document merged manifest as effective permission inventory](techniques/document-merged-manifest-as-effective-permission-inventory.md) — Route readers to the merged manifest for the selected variant.
- [Document manifest merge contribution provenance](techniques/document-manifest-merge-contribution-provenance.md) — Point to the merge report and identify the contributing source set or dependency.
- [Document build-time manifest placeholder substitution](techniques/document-build-time-manifest-placeholder-substitution.md) — Document the effective non-secret value per variant and where it originates.

### android signing

- [Distinguish Android upload key from app signing key](techniques/distinguish-android-upload-key-from-app-signing-key.md) — Name the purpose of each key and which public fingerprint is needed for integration.
- [Document debug versus release signing fingerprint](techniques/document-debug-versus-release-signing-fingerprint.md) — List the non-secret certificate fingerprint expected for each supported variant.
- [Document signing configuration secret location boundary](techniques/document-signing-configuration-secret-location-boundary.md) — Explain which local or CI secret inputs the signing route expects without exposing credentials.

### electron packaging

- [Distinguish packaged application from platform installer](techniques/distinguish-packaged-application-from-platform-installer.md) — Label runnable unpacked builds separately from platform-specific installers.
- [Document packaging target architecture per installer](techniques/document-packaging-target-architecture-per-installer.md) — Associate each installer with its actual target platform and architecture.
- [Distinguish development desktop runtime from packaged launch](techniques/distinguish-development-desktop-runtime-from-packaged-launch.md) — State which services and assets are bundled versus development-only.

### electron updates

- [Document desktop update check versus installation state](techniques/document-desktop-update-check-versus-installation-state.md) — Show the distinct checking, downloaded and installed states as reported by the actual app.
- [Document desktop update feed target identity](techniques/document-desktop-update-feed-target-identity.md) — Map the update source to the package type and intended release environment.
- [Document differential update fallback expectation](techniques/document-differential-update-fallback-expectation.md) — State whether the selected updater supports incremental packages and how fallback is reported.

### wasm loading

- [Document WebAssembly module compilation versus instantiation](techniques/document-webassembly-module-compilation-versus-instantiation.md) — Separate module preparation from instantiation and identify the returned object used in the example.
- [Document WebAssembly host import requirements](techniques/document-webassembly-host-import-requirements.md) — List the required import interface and point to the supported host adapter.
- [Document streamed WebAssembly response type requirement](techniques/document-streamed-webassembly-response-type-requirement.md) — Describe the required response content type and any supported fallback route.
- [Document WebAssembly export to host call mapping](techniques/document-webassembly-export-to-host-call-mapping.md) — List the intended exported function names and any adapter required by the binding.

### spdx expressions

- [Distinguish alternative license selection from cumulative obligations](techniques/distinguish-alternative-license-selection-from-cumulative-obligations.md) — Explain the expression's choice or combined-obligation semantics without changing its legal terms.
- [Document license exception binding to specific license](techniques/document-license-exception-binding-to-specific-license.md) — Preserve grouping and explain which license the exception qualifies.
- [Document custom license reference resolution](techniques/document-custom-license-reference-resolution.md) — Map the custom reference to its authoritative license text and applicable scope.
- [Document compound license expression grouping](techniques/document-compound-license-expression-grouping.md) — Display the complete expression with intentional parentheses and link its authoritative metadata.

## v0.1.7 cloud, robotics and development environment research expansion

### devcontainer lifecycle

- [Distinguish host initialization from container setup](techniques/distinguish-host-initialization-from-container-setup.md) — Label each hook with its execution host and prerequisites.
- [Document rebuild versus restart effects](techniques/document-rebuild-versus-restart-effects.md) — Identify changes requiring rebuild and state what persists.
- [Explain attachment hook recurrence](techniques/explain-attachment-hook-recurrence.md) — Describe attachment hooks as recurring and make commands idempotent.
- [Expose lifecycle readiness boundary](techniques/expose-lifecycle-readiness-boundary.md) — State which lifecycle stage establishes readiness.
- [Identify remote and container user roles](techniques/identify-remote-and-container-user-roles.md) — Describe each user setting and expected ownership.
- [Separate remote from container environment variables](techniques/separate-remote-from-container-environment-variables.md) — Document the scope of each variable injection mechanism.
- [Describe workspace mount and working directory](techniques/describe-workspace-mount-and-working-directory.md) — Publish mount destination and editor workspace directory separately.
- [List development container feature inputs](techniques/list-development-container-feature-inputs.md) — Document enabled feature IDs, versions and options.

### codespaces

- [Publish prebuild eligibility conditions](techniques/publish-prebuild-eligibility-conditions.md) — List eligible branches, configurations and regions.
- [Distinguish prebuild freshness from source freshness](techniques/distinguish-prebuild-freshness-from-source-freshness.md) — Explain update triggers and which setup executes after creation.
- [Explain fallback when prebuild is unavailable](techniques/explain-fallback-when-prebuild-is-unavailable.md) — Describe normal creation fallback and progress indicators.
- [Document prebuild resource tradeoffs](techniques/document-prebuild-resource-tradeoffs.md) — List update cadence and resource considerations.

### codespaces network

- [Explain forwarded port visibility](techniques/explain-forwarded-port-visibility.md) — State default visibility and authorized sharing conditions.
- [Separate local listening address from forwarded URL](techniques/separate-local-listening-address-from-forwarded-url.md) — Show the internal port and the platform-provided preview route.
- [Specify browser callback host for remote development](techniques/specify-browser-callback-host-for-remote-development.md) — Document the approved preview hostname and provider configuration.

### codespaces secrets

- [List workspace secret names without values](techniques/list-workspace-secret-names-without-values.md) — Publish names, owners and intended access scopes only.
- [Describe workspace secret availability timing](techniques/describe-workspace-secret-availability-timing.md) — Explain when secret changes become available and necessary restart actions.
- [Differentiate workspace secrets from automation secrets](techniques/differentiate-workspace-secrets-from-automation-secrets.md) — Map each workflow to its credential source.

### lambda invocation

- [Differentiate invocation acceptance from execution success](techniques/differentiate-invocation-acceptance-from-execution-success.md) — Explain the response boundary and where execution outcomes are observed.
- [Expose synchronous function error envelope](techniques/expose-synchronous-function-error-envelope.md) — Document how function failures appear in returned metadata or payload.
- [Describe invocation payload encoding](techniques/describe-invocation-payload-encoding.md) — Provide the accepted content encoding and minimal event structure.
- [Document invocation timeout ownership](techniques/document-invocation-timeout-ownership.md) — State timeout boundaries and avoid promising cancellation.

### lambda versions

- [Distinguish unpublished function from published revision](techniques/distinguish-unpublished-function-from-published-revision.md) — State whether each example uses a published version or mutable target.
- [Document version snapshot coverage](techniques/document-version-snapshot-coverage.md) — Identify which configuration belongs to the version and which remains external.

### lambda alias

- [Describe alias traffic weight semantics](techniques/describe-alias-traffic-weight-semantics.md) — Explain probabilistic routing and observation limits.
- [Distinguish alias rollback from data rollback](techniques/distinguish-alias-rollback-from-data-rollback.md) — Describe code routing rollback separately from data recovery.
- [Expose executed function revision in diagnostics](techniques/expose-executed-function-revision-in-diagnostics.md) — Explain how to capture the executed version in logs or metadata.

### lambda concurrency

- [Differentiate reserved concurrency from preinitialized capacity](techniques/differentiate-reserved-concurrency-from-preinitialized-capacity.md) — Describe reserved limits separately from provisioned environments.
- [Document throttling at concurrency boundaries](techniques/document-throttling-at-concurrency-boundaries.md) — Describe the throttling response and supported retry strategy.
- [Identify account and function concurrency scopes](techniques/identify-account-and-function-concurrency-scopes.md) — Explain the account scope and the function reservation.

### lambda event sources

- [Distinguish event source polling from direct invocation](techniques/distinguish-event-source-polling-from-direct-invocation.md) — Identify who polls and how batches reach the handler.
- [Describe event batch failure granularity](techniques/describe-event-batch-failure-granularity.md) — Explain supported partial failure reporting and duplicate handling.
- [Explain consumer starting position for retained streams](techniques/explain-consumer-starting-position-for-retained-streams.md) — State the selected starting position and replay implications.
- [Publish event mapping pause behavior](techniques/publish-event-mapping-pause-behavior.md) — Describe what stopping consumption changes and what remains.

### lambda async

- [Distinguish failure destination from dead letter payload](techniques/distinguish-failure-destination-from-dead-letter-payload.md) — Describe which destination is configured and its record envelope.
- [Document event retention age boundary](techniques/document-event-retention-age-boundary.md) — State the configured age and retry limits.
- [Describe destination delivery failure observation](techniques/describe-destination-delivery-failure-observation.md) — Identify delivery failure signals and investigation route.

### s3 versioning

- [Expose object version identifiers in recovery examples](techniques/expose-object-version-identifiers-in-recovery-examples.md) — Show how to identify the exact version used in a recovery.
- [Explain delete marker visibility](techniques/explain-delete-marker-visibility.md) — Describe current visibility separately from retained versions.
- [Differentiate suspended versioning from never enabled](techniques/differentiate-suspended-versioning-from-never-enabled.md) — Describe the state transition and retained data behavior.
- [Document version-specific retention costs](techniques/document-version-specific-retention-costs.md) — Include noncurrent versions in storage planning.

### s3 signed access

- [Describe presigned URL credential lifetime ceiling](techniques/describe-presigned-url-credential-lifetime-ceiling.md) — State both expiry boundaries.
- [Label presigned URLs as sensitive capabilities](techniques/label-presigned-urls-as-sensitive-capabilities.md) — Use redacted examples and describe secure distribution.
- [Distinguish upload and download signed operations](techniques/distinguish-upload-and-download-signed-operations.md) — Document method and required request conditions.

### s3 multipart

- [Distinguish multipart upload completion from part transfer](techniques/distinguish-multipart-upload-completion-from-part-transfer.md) — Document the completion operation and final object check.
- [Publish incomplete upload cleanup ownership](techniques/publish-incomplete-upload-cleanup-ownership.md) — Explain responsibility for aborting or expiring incomplete uploads.
- [Document multipart part ordering contract](techniques/document-multipart-part-ordering-contract.md) — Describe ordered part identifiers and completion manifest.
- [Distinguish multipart ETag from content checksum](techniques/distinguish-multipart-etag-from-content-checksum.md) — Identify the supported checksum mechanism and avoid universal ETag assumptions.

### ros nodes

- [Map robot node responsibilities to graph interfaces](techniques/map-robot-node-responsibilities-to-graph-interfaces.md) — List each node and the topics, services or actions it owns.
- [Differentiate node name from executable identity](techniques/differentiate-node-name-from-executable-identity.md) — Show executable names and resolved node names separately.
- [Describe namespace effects on robotics interfaces](techniques/describe-namespace-effects-on-robotics-interfaces.md) — Show namespace and resolved example interface names.
- [Separate graph discovery from functional readiness](techniques/separate-graph-discovery-from-functional-readiness.md) — Document discovery and a separate safe readiness check.

### esp ota

- [Explain firmware update slot layout](techniques/explain-firmware-update-slot-layout.md) — Describe the supported partition layout and image roles.
- [Differentiate installed image from validated firmware](techniques/differentiate-installed-image-from-validated-firmware.md) — Describe the validation milestone before declaring the update successful.
- [Document firmware rollback eligibility](techniques/document-firmware-rollback-eligibility.md) — State rollback prerequisites and supported limitations.
- [Identify interruption behavior during firmware update](techniques/identify-interruption-behavior-during-firmware-update.md) — Describe documented interruption outcomes and recovery route for supported hardware.
- [Separate firmware version from hardware compatibility](techniques/separate-firmware-version-from-hardware-compatibility.md) — List supported board and partition configurations alongside firmware version.

### kicad fabrication

- [Differentiate editable PCB source from fabrication output](techniques/differentiate-editable-pcb-source-from-fabrication-output.md) — Label editable design files and generated manufacturing files separately.
- [Map fabrication layers to board functions](techniques/map-fabrication-layers-to-board-functions.md) — List exported layers and their purpose.
- [Document drill file origin consistency](techniques/document-drill-file-origin-consistency.md) — State the coordinate origin convention for the exported package.
- [Distinguish fabrication from assembly deliverables](techniques/distinguish-fabrication-from-assembly-deliverables.md) — List fabrication and assembly artifacts as separate deliverables.
- [Publish board stackup as manufacturing metadata](techniques/publish-board-stackup-as-manufacturing-metadata.md) — Record approved stackup and relevant manufacturing constraints.

### qgis projections

- [Differentiate assigned and transformed coordinate systems](techniques/differentiate-assigned-and-transformed-coordinate-systems.md) — Explain assignment versus coordinate transformation and when each applies.
- [Publish project display CRS separately from layer CRS](techniques/publish-project-display-crs-separately-from-layer-crs.md) — Document project and source layer coordinate systems.
- [Describe coordinate transformation operation choice](techniques/describe-coordinate-transformation-operation-choice.md) — Identify the selected operation and required grids where relevant.
- [Label map measurement units and projection scope](techniques/label-map-measurement-units-and-projection-scope.md) — State measurement units, CRS and appropriate extent.
- [Publish geographic extent constraints for projections](techniques/publish-geographic-extent-constraints-for-projections.md) — Document intended geographic coverage and limitations.

### godot import

- [Distinguish original game assets from imported cache](techniques/distinguish-original-game-assets-from-imported-cache.md) — Identify source files and reproducible imported artifacts.
- [Document game asset reimport triggers](techniques/document-game-asset-reimport-triggers.md) — Show how import changes become effective.
- [Identify platform specific asset import assumptions](techniques/identify-platform-specific-asset-import-assumptions.md) — State relevant target settings and supported platform differences.
- [Explain asset import setting persistence](techniques/explain-asset-import-setting-persistence.md) — Identify the project-managed import metadata that should be retained.

### unity addressables

- [Differentiate player build from addressable content build](techniques/differentiate-player-build-from-addressable-content-build.md) — Document both build outputs and their relationship.
- [Map addressable profile to content hosting environment](techniques/map-addressable-profile-to-content-hosting-environment.md) — Identify profile, resolved paths and environment.
- [Publish content catalog compatibility boundary](techniques/publish-content-catalog-compatibility-boundary.md) — State the supported relationship between player and content versions.
- [Distinguish local and remote game content availability](techniques/distinguish-local-and-remote-game-content-availability.md) — Label offline-capable features and network-dependent content.

## v0.1.8 data contracts, reproducibility and accessibility research expansion

### json schema object

- [Distinguish declared properties from required properties](techniques/distinguish-declared-properties-from-required-properties.md) — Show the required set separately from supported optional keys.
- [Document unknown object property handling](techniques/document-unknown-object-property-handling.md) — State the additional-property policy and illustrate rejection or acceptance.
- [Explain pattern based object keys](techniques/explain-pattern-based-object-keys.md) — Show accepted key patterns and representative counterexamples.
- [Describe conditional property dependencies](techniques/describe-conditional-property-dependencies.md) — Explain required companion fields when a trigger property is present.
- [Separate object cardinality from field presence](techniques/separate-object-cardinality-from-field-presence.md) — List count limits and required names independently.

### json schema composition

- [Distinguish exclusive and inclusive schema alternatives](techniques/distinguish-exclusive-and-inclusive-schema-alternatives.md) — Describe whether overlapping matches are permitted.
- [Explain intersection rather than schema inheritance](techniques/explain-intersection-rather-than-schema-inheritance.md) — Show that all applicable constraints must pass.
- [Document negated schema exclusions](techniques/document-negated-schema-exclusions.md) — Show the excluded instance and an accepted counterpart.

### json schema annotations

- [Distinguish schema default annotation from automatic assignment](techniques/distinguish-schema-default-annotation-from-automatic-assignment.md) — Explain whether the application actually applies defaults.
- [Separate read only schema annotation from access enforcement](techniques/separate-read-only-schema-annotation-from-access-enforcement.md) — Explain annotation meaning and independently enforced write policy.
- [Label illustrative schema examples as nonexhaustive](techniques/label-illustrative-schema-examples-as-nonexhaustive.md) — Distinguish examples from constraints and enumerated values.

### hypothesis replay

- [Preserve minimized property test counterexample](techniques/preserve-minimized-property-test-counterexample.md) — Record the smallest reported failing input as a regression fixture.
- [Distinguish generated case cache from durable regression fixture](techniques/distinguish-generated-case-cache-from-durable-regression-fixture.md) — Document cache reuse and a committed explicit reproduction separately.
- [Explain replay token version dependence](techniques/explain-replay-token-version-dependence.md) — State relevant framework version and preserve a human-readable input when possible.

### coverage branch

- [Differentiate executed statements from traversed branches](techniques/differentiate-executed-statements-from-traversed-branches.md) — Label statement and branch coverage independently.
- [Document structurally partial branch treatment](techniques/document-structurally-partial-branch-treatment.md) — Explain the specific unreachable transition and justification for exclusions.
- [Explain branch report missing destination notation](techniques/explain-branch-report-missing-destination-notation.md) — Describe how to read a missing edge and map it to behavior.

### coverage context

- [Attribute coverage to execution context](techniques/attribute-coverage-to-execution-context.md) — Explain context labels and the context-specific report route.
- [Distinguish static and dynamic coverage context](techniques/distinguish-static-and-dynamic-coverage-context.md) — Document the chosen context dimensions.
- [Document coverage context retention when merging](techniques/document-coverage-context-retention-when-merging.md) — Describe retained labels and compatible collection settings.

### airflow runs

- [Separate workflow data interval from wall clock execution](techniques/separate-workflow-data-interval-from-wall-clock-execution.md) — Document interval start and end independently from actual run time.
- [Explain historical interval catchup behavior](techniques/explain-historical-interval-catchup-behavior.md) — State catchup configuration and expected interval creation.
- [Describe explicit backfill scope](techniques/describe-explicit-backfill-scope.md) — Document the selected interval range and side-effect expectations.
- [Differentiate DAG run result from every task result](techniques/differentiate-dag-run-result-from-every-task-result.md) — Explain terminal-state aggregation and review relevant task states.

### airflow pools

- [Map workflow task pools to constrained resources](techniques/map-workflow-task-pools-to-constrained-resources.md) — Document pool assignment and protected resource.
- [Explain weighted pool slot consumption](techniques/explain-weighted-pool-slot-consumption.md) — Show slot weight for expensive tasks.
- [Document deferred task slot accounting](techniques/document-deferred-task-slot-accounting.md) — State whether deferred tasks count in the pool.

### dbt tests

- [Explain failing row semantics of data tests](techniques/explain-failing-row-semantics-of-data-tests.md) — Describe that returned rows identify violating records.
- [Distinguish reusable generic and bespoke data tests](techniques/distinguish-reusable-generic-and-bespoke-data-tests.md) — Explain generic parameters versus standalone SQL tests.
- [Document data test warning versus failure threshold](techniques/document-data-test-warning-versus-failure-threshold.md) — State configured thresholds and pipeline treatment.
- [Publish relationship test null handling](techniques/publish-relationship-test-null-handling.md) — Document null policy and separate required-value check.

### dbt history

- [Differentiate current state model from historical snapshot](techniques/differentiate-current-state-model-from-historical-snapshot.md) — Label current-state and history-preserving outputs.
- [Document historical row validity intervals](techniques/document-historical-row-validity-intervals.md) — Explain validity columns and current-row convention.
- [Explain incremental rebuild equivalence expectations](techniques/explain-incremental-rebuild-equivalence-expectations.md) — State supported equivalence assumptions and known exceptions.

### xarray io

- [Distinguish encoded scientific values from decoded values](techniques/distinguish-encoded-scientific-values-from-decoded-values.md) — Describe scale and offset metadata and decoded units.
- [Document nonstandard calendar interpretation](techniques/document-nonstandard-calendar-interpretation.md) — Name calendar and compatible decoding route.
- [Explain scientific missing value encoding](techniques/explain-scientific-missing-value-encoding.md) — State fill-value convention and decoded representation.
- [Separate storage chunk layout from computation chunk layout](techniques/separate-storage-chunk-layout-from-computation-chunk-layout.md) — Document on-disk chunks and in-memory task chunks separately.
- [Publish dataset group selection path](techniques/publish-dataset-group-selection-path.md) — Name the group path used by each example.

### dvc pipeline

- [Separate pipeline declaration from resolved execution lock](techniques/separate-pipeline-declaration-from-resolved-execution-lock.md) — Identify editable stage declarations and resolved lock records.
- [Document stage dependency invalidation boundary](techniques/document-stage-dependency-invalidation-boundary.md) — List dependency files and relevant parameters explicitly.
- [Explain parameter key granularity in pipelines](techniques/explain-parameter-key-granularity-in-pipelines.md) — Document tracked parameter keys per stage.
- [Distinguish cached pipeline outputs from persistent outputs](techniques/distinguish-cached-pipeline-outputs-from-persistent-outputs.md) — State output options and their lifecycle implications.

### wcag focus

- [Show keyboard focus visibility under fixed overlays](techniques/show-keyboard-focus-visibility-under-fixed-overlays.md) — Document a keyboard test for controls near viewport boundaries.
- [Record focus visibility at zoomed layouts](techniques/record-focus-visibility-at-zoomed-layouts.md) — Include zoom and viewport conditions in the accessibility report.

### wcag status

- [Document assistive announcement of asynchronous results](techniques/document-assistive-announcement-of-asynchronous-results.md) — Describe expected announcement and test with supported assistive software.
- [Distinguish status announcement from dialog focus movement](techniques/distinguish-status-announcement-from-dialog-focus-movement.md) — Document whether feedback preserves focus or opens an interactive dialog.

### wcag interaction

- [Document pointer drag alternative for essential operations](techniques/document-pointer-drag-alternative-for-essential-operations.md) — Show the supported non-drag path and its limitations.
- [Publish text resizing behavior without content loss](techniques/publish-text-resizing-behavior-without-content-loss.md) — Specify the text resizing test and check clipped content.
- [Document accessible name alignment with visible control text](techniques/document-accessible-name-alignment-with-visible-control-text.md) — State the expected accessible name and compare it with visible text.
- [Describe noncolor indication of validation errors](techniques/describe-noncolor-indication-of-validation-errors.md) — Show accompanying text or another meaningful indicator.
- [Document accessible authentication alternative availability](techniques/document-accessible-authentication-alternative-availability.md) — List supported accessible authentication routes without claiming universal compliance.
- [Explain input assistance error correction route](techniques/explain-input-assistance-error-correction-route.md) — Show the correction message and required format.
- [Document keyboard shortcut remapping scope](techniques/document-keyboard-shortcut-remapping-scope.md) — Explain disablement, remapping or focus-specific behavior where supported.

### schema dialect

- [Publish JSON Schema dialect identifier](techniques/publish-json-schema-dialect-identifier.md) — State the dialect and compatible validator configuration.
- [Distinguish custom schema vocabulary support from general validation](techniques/distinguish-custom-schema-vocabulary-support-from-general-validation.md) — Identify the extension and validator that implements it.

## v0.1.9 browser and integration research expansion

### react hydration

- [Distinguish server HTML availability from client hydration](techniques/distinguish-server-html-availability-from-client-hydration.md) — Explain when static content becomes interactive and the expected readiness signal.
- [Document server and client initial markup agreement](techniques/document-server-and-client-initial-markup-agreement.md) — Identify the inputs that must agree at initial render.
- [Explain intentionally divergent client render phase](techniques/explain-intentionally-divergent-client-render-phase.md) — Describe the initial shared rendering and subsequent client-only update.
- [Identify hydration recoverable error observation](techniques/identify-hydration-recoverable-error-observation.md) — Publish the diagnostic route without implying recovery proves correctness.
- [Document unique identifier prefix across roots](techniques/document-unique-identifier-prefix-across-roots.md) — Specify how generated IDs remain consistent and distinct across roots.

### react suspense

- [Show asynchronous fallback and resolved component states](techniques/show-asynchronous-fallback-and-resolved-component-states.md) — Illustrate both pending and completed user-visible states.
- [Explain nested loading boundary reveal order](techniques/explain-nested-loading-boundary-reveal-order.md) — Document which content can appear while another region remains pending.
- [Distinguish stale content transition from blank loading state](techniques/distinguish-stale-content-transition-from-blank-loading-state.md) — Explain how users recognize that displayed results are being refreshed.
- [Document boundary reset identity during navigation](techniques/document-boundary-reset-identity-during-navigation.md) — Describe when navigation resets the boundary to new content identity.

### service worker

- [Publish service worker registration scope](techniques/publish-service-worker-registration-scope.md) — List registration scope and intended controlled pages.
- [Differentiate installed worker from controlling worker](techniques/differentiate-installed-worker-from-controlling-worker.md) — Explain the transition required before its behavior becomes observable.
- [Document worker cache version cleanup](techniques/document-worker-cache-version-cleanup.md) — Explain when obsolete caches are retired and what data is unaffected.
- [Separate offline fallback route from cached successful response](techniques/separate-offline-fallback-route-from-cached-successful-response.md) — Describe which route is shown when requested content is unavailable.
- [Specify service worker secure context prerequisite](techniques/specify-service-worker-secure-context-prerequisite.md) — Explain the permitted development and deployment origins.

### html validation

- [Differentiate browser constraint checks from server validation](techniques/differentiate-browser-constraint-checks-from-server-validation.md) — Explain why server-side acceptance remains a separate contract.
- [Document custom validity clearing behavior](techniques/document-custom-validity-clearing-behavior.md) — Explain when the application removes stale custom validity.
- [Explain programmatic submission validation boundary](techniques/explain-programmatic-submission-validation-boundary.md) — Specify whether the chosen submission path invokes constraint validation.
- [Document form value step alignment](techniques/document-form-value-step-alignment.md) — Show the allowed increment and applicable reference value.

### custom elements

- [Distinguish custom element registration from markup insertion](techniques/distinguish-custom-element-registration-from-markup-insertion.md) — Describe when inserted markup gains its custom behavior.
- [Document custom element attribute observation](techniques/document-custom-element-attribute-observation.md) — List observed attributes separately from internal state.
- [Explain custom element connection callback recurrence](techniques/explain-custom-element-connection-callback-recurrence.md) — Describe repeated setup and cleanup expectations.
- [Separate custom element property input from attribute syntax](techniques/separate-custom-element-property-input-from-attribute-syntax.md) — Show which inputs can be serialized in HTML and which require code.

### css cascade

- [Document stylesheet origin precedence assumptions](techniques/document-stylesheet-origin-precedence-assumptions.md) — Explain which origin and importance govern intended overrides.
- [Explain cascade layer ordering contract](techniques/explain-cascade-layer-ordering-contract.md) — Publish intended layer ordering for extension authors.
- [Differentiate selector specificity from earlier cascade decisions](techniques/differentiate-selector-specificity-from-earlier-cascade-decisions.md) — Describe layer or origin decisions before specificity.
- [Document source order tie resolution](techniques/document-source-order-tie-resolution.md) — Explain when later declarations win.

### indexeddb

- [Document browser database upgrade transaction boundary](techniques/document-browser-database-upgrade-transaction-boundary.md) — Explain when structural migrations can execute.
- [Explain blocked browser database upgrade recovery](techniques/explain-blocked-browser-database-upgrade-recovery.md) — Describe why a new version can wait and how supported clients release connections.
- [Distinguish request success from transaction completion](techniques/distinguish-request-success-from-transaction-completion.md) — Describe the event that establishes successful transaction completion.
- [Document key path and generated key choices](techniques/document-key-path-and-generated-key-choices.md) — Explain inline keys, out-of-line keys or generated keys as applicable.

### webhooks

- [Separate webhook event receipt from downstream work completion](techniques/separate-webhook-event-receipt-from-downstream-work-completion.md) — Document acknowledgment and durable processing as separate milestones.
- [Document webhook signature input preservation](techniques/document-webhook-signature-input-preservation.md) — Explain which original request representation the verification routine needs.
- [Explain webhook arrival order uncertainty](techniques/explain-webhook-arrival-order-uncertainty.md) — State ordering assumptions and supported reconciliation strategy.
- [Describe webhook delivery attempt versus event identity](techniques/describe-webhook-delivery-attempt-versus-event-identity.md) — Document which identity associates repeated deliveries with one event.
- [Publish webhook subscription event selection](techniques/publish-webhook-subscription-event-selection.md) — List required notifications and unsupported types.

### idempotent api

- [Document idempotency key operation identity](techniques/document-idempotency-key-operation-identity.md) — Explain how one logical operation retains one key.
- [Explain changed request parameters with reused keys](techniques/explain-changed-request-parameters-with-reused-keys.md) — State what happens when a reused key accompanies different parameters.
- [Publish idempotency retention boundary](techniques/publish-idempotency-retention-boundary.md) — State the documented retention scope and avoid promising indefinite replay safety.

### docker build cache

- [Document dependency layer ordering for build caching](techniques/document-dependency-layer-ordering-for-build-caching.md) — Explain which changes invalidate dependency installation.
- [Distinguish build cache mount from image contents](techniques/distinguish-build-cache-mount-from-image-contents.md) — Explain that cache contents are not automatically runtime artifacts.
- [Describe external build cache portability boundary](techniques/describe-external-build-cache-portability-boundary.md) — Identify cache source, compatibility and fallback when unavailable.
- [Document build context exclusion effect on cache inputs](techniques/document-build-context-exclusion-effect-on-cache-inputs.md) — List relevant ignored paths and explain their relation to build input scope.

## v0.1.10 repository operations, releases and runtime research expansion

### git bisect

- [Document reproducible regression search endpoints](techniques/document-reproducible-regression-search-endpoints.md) — Record a demonstrably working and failing revision and the exact predicate.
- [Describe untestable regression search revisions](techniques/describe-untestable-regression-search-revisions.md) — Explain how to record an untestable revision rather than invent a result.
- [Publish automated regression search exit contract](techniques/publish-automated-regression-search-exit-contract.md) — State how the script distinguishes pass, fail and skip.
- [Retain regression search decision log](techniques/retain-regression-search-decision-log.md) — Preserve the search decisions alongside the result.
- [Describe regression search restoration procedure](techniques/describe-regression-search-restoration-procedure.md) — Document the normal reset of the search session and protect uncommitted work.

### git reflog

- [Distinguish local ref movement history from commit history](techniques/distinguish-local-ref-movement-history-from-commit-history.md) — Show where previous local ref values are recorded.
- [Explain reflog locality boundary](techniques/explain-reflog-locality-boundary.md) — State that local reference history is not a shared remote backup.
- [Document reflog time selector interpretation](techniques/document-reflog-time-selector-interpretation.md) — Resolve the chosen entry to an exact commit before citing it.
- [Describe reflog expiration limitations](techniques/describe-reflog-expiration-limitations.md) — Document applicable retention settings and avoid guarantees.
- [Show nonmutating inspection before ref recovery](techniques/show-nonmutating-inspection-before-ref-recovery.md) — Show inspection of the recovered commit and creation of a separate recovery branch if needed.

### git rerere

- [Explain recorded merge conflict resolution reuse](techniques/explain-recorded-merge-conflict-resolution-reuse.md) — Describe optional reuse of recorded resolutions and review requirements.
- [Distinguish reused resolution from accepted staged content](techniques/distinguish-reused-resolution-from-accepted-staged-content.md) — Document review of working-tree and index state before committing.
- [Document local conflict resolution cache boundary](techniques/document-local-conflict-resolution-cache-boundary.md) — State where reuse knowledge exists and its portability limits.
- [Describe incorrect remembered resolution recovery](techniques/describe-incorrect-remembered-resolution-recovery.md) — Document the supported route for discarding that remembered resolution and resolving afresh.

### github releases

- [Differentiate release draft from published version availability](techniques/differentiate-release-draft-from-published-version-availability.md) — Label preparation and publication as separate states.
- [Distinguish source archive from maintainer uploaded binary](techniques/distinguish-source-archive-from-maintainer-uploaded-binary.md) — Label each download by artifact kind.
- [Document release tag target identity](techniques/document-release-tag-target-identity.md) — Record the tag and resolved source commit.
- [Describe latest release designation policy](techniques/describe-latest-release-designation-policy.md) — Explain the host's latest designation and project recommendation.
- [Publish release asset naming selection rules](techniques/publish-release-asset-naming-selection-rules.md) — Map artifact naming fields to platform and architecture.

### github rendering

- [Distinguish repository file preview from complete dataset](techniques/distinguish-repository-file-preview-from-complete-dataset.md) — State preview limitations and provide a full-data inspection route.
- [Explain notebook rendering without kernel execution](techniques/explain-notebook-rendering-without-kernel-execution.md) — Label saved rendering separately from execution evidence.
- [Document spatial file preview support boundary](techniques/document-spatial-file-preview-support-boundary.md) — Identify the supported preview format and an external inspection route.
- [Explain rich document diff versus raw source diff](techniques/explain-rich-document-diff-versus-raw-source-diff.md) — State which view establishes source changes and which helps visual review.
- [Document large binary preview fallback route](techniques/document-large-binary-preview-fallback-route.md) — Offer an authorized download and appropriate viewer route.

### actions cache

- [Explain exact and prefix cache restoration outcomes](techniques/explain-exact-and-prefix-cache-restoration-outcomes.md) — Label exact hit, fallback and miss separately.
- [Document cache accessibility across branch scopes](techniques/document-cache-accessibility-across-branch-scopes.md) — State applicable cache visibility for the intended workflow event.
- [Explain cache save after successful job boundary](techniques/explain-cache-save-after-successful-job-boundary.md) — Describe the configured save mechanism and success conditions.
- [Distinguish cache version metadata from user cache key](techniques/distinguish-cache-version-metadata-from-user-cache-key.md) — Document relevant path and compression compatibility boundaries.
- [Publish cache eviction tolerance](techniques/publish-cache-eviction-tolerance.md) — Document a complete cold-build path and cache as optimization.

### actions matrix

- [Document matrix include expansion effects](techniques/document-matrix-include-expansion-effects.md) — Publish the resulting intended matrix and include semantics.
- [Explain matrix exclude omissions](techniques/explain-matrix-exclude-omissions.md) — State excluded combinations and their rationale.
- [Distinguish matrix parallel limit from total job count](techniques/distinguish-matrix-parallel-limit-from-total-job-count.md) — Document total planned jobs separately from concurrency.
- [Explain dynamic matrix input producer contract](techniques/explain-dynamic-matrix-input-producer-contract.md) — Document producer output shape and consumer interpretation.
- [Identify matrix independent job output ambiguity](techniques/identify-matrix-independent-job-output-ambiguity.md) — Describe distinct output naming or per-job artifact strategy.

### semver

- [Document public compatibility surface before applying semantic versioning](techniques/document-public-compatibility-surface-before-applying-semantic-versioning.md) — Define its public API or contract before explaining increments. **Retired duplicate; use `declare-public-interface-boundary`.**
- [Explain premajor stability convention](techniques/explain-premajor-stability-convention.md) — State actual compatibility expectations during initial development.
- [Distinguish prerelease precedence from build metadata](techniques/distinguish-prerelease-precedence-from-build-metadata.md) — Explain which identifiers affect version precedence.
- [Document deprecation before incompatible removal policy](techniques/document-deprecation-before-incompatible-removal-policy.md) — Record the deprecation release and planned replacement under project policy.
- [Explain immutable published version content expectation](techniques/explain-immutable-published-version-content-expectation.md) — Describe corrected-release practice rather than changing existing version contents.

### changelog

- [Separate unreleased changes from published changelog entries](techniques/separate-unreleased-changes-from-published-changelog-entries.md) — Keep pending changes in an explicitly unreleased section.
- [Categorize user facing change intent](techniques/categorize-user-facing-change-intent.md) — Group changes by meaningful user impact such as fixes and removals.
- [Document changelog withdrawn release notation](techniques/document-changelog-withdrawn-release-notation.md) — Preserve the entry and clearly mark its withdrawn state.
- [Link changelog version comparison ranges](techniques/link-changelog-version-comparison-ranges.md) — Link the comparison between appropriate release tags.
- [Use unambiguous changelog date format](techniques/use-unambiguous-changelog-date-format.md) — Use a clearly specified date format for release entries.

### conventional commits

- [Document commit type to release automation mapping](techniques/document-commit-type-to-release-automation-mapping.md) — State actual configured type-to-release behavior.
- [Explain optional commit scope semantics](techniques/explain-optional-commit-scope-semantics.md) — Describe project-specific scope vocabulary and its purpose.
- [Distinguish breaking change footer from ordinary description](techniques/distinguish-breaking-change-footer-from-ordinary-description.md) — Show accepted breaking-change markers and migration detail.
- [Document squash message as release analysis input](techniques/document-squash-message-as-release-analysis-input.md) — Identify which resulting commit message the automation consumes.
- [Separate structured commit convention from semantic correctness](techniques/separate-structured-commit-convention-from-semantic-correctness.md) — Require the actual change to justify the declared type.

### python argparse

- [Document CLI long option abbreviation policy](techniques/document-cli-long-option-abbreviation-policy.md) — State whether abbreviations are supported and prefer complete flags in examples.
- [Explain mutually exclusive command option groups](techniques/explain-mutually-exclusive-command-option-groups.md) — List mutually exclusive flags and required selection if applicable. **Retired duplicate; use `explain-mutually-exclusive-command-options`.**
- [Document repeatable CLI option accumulation](techniques/document-repeatable-cli-option-accumulation.md) — Explain accumulation versus replacement behavior.
- [Distinguish subcommand option ownership](techniques/distinguish-subcommand-option-ownership.md) — Show where each option belongs in the invocation. **Retired duplicate; use `document-option-scope-before-and-after-a-subcommand`.**
- [Explain CLI argument file expansion](techniques/explain-cli-argument-file-expansion.md) — Specify the configured prefix and argument file parsing rules.

### python logging

- [Document named logger hierarchy and propagation](techniques/document-named-logger-hierarchy-and-propagation.md) — Explain logger names and propagation settings.
- [Distinguish logger level from handler threshold](techniques/distinguish-logger-level-from-handler-threshold.md) — Describe both filtering boundaries.
- [Explain logging configuration schema version](techniques/explain-logging-configuration-schema-version.md) — Identify the supported schema version and validation route.
- [Describe logging configuration replacement of existing loggers](techniques/describe-logging-configuration-replacement-of-existing-loggers.md) — State the chosen existing-logger policy.
- [Explain incremental logging configuration scope](techniques/explain-incremental-logging-configuration-scope.md) — Document the settings that can change in that mode.

### systemd service

- [Distinguish process startup from service readiness declaration](techniques/distinguish-process-startup-from-service-readiness-declaration.md) — Document the service type and intended readiness signal.
- [Document oneshot service active state meaning](techniques/document-oneshot-service-active-state-meaning.md) — Explain the unit's configured active-state behavior after exit.
- [Explain service restart policy versus manual stop](techniques/explain-service-restart-policy-versus-manual-stop.md) — State which exit conditions invoke restart and distinguish administrative stop.
- [Publish service exit status success mapping](techniques/publish-service-exit-status-success-mapping.md) — Document configured success statuses and application meanings.
- [Document service stop timeout escalation boundary](techniques/document-service-stop-timeout-escalation-boundary.md) — Describe configured stop deadline and application shutdown obligations.

### systemd timer

- [Differentiate calendar timer from monotonic timer](techniques/differentiate-calendar-timer-from-monotonic-timer.md) — State which timer mechanism governs the schedule.
- [Explain persistent timer missed activation behavior](techniques/explain-persistent-timer-missed-activation-behavior.md) — Document persistence setting and supported catch-up behavior.
- [Describe timer accuracy window](techniques/describe-timer-accuracy-window.md) — State the accuracy setting and timing expectations.
- [Document randomized timer delay](techniques/document-randomized-timer-delay.md) — Explain the configured randomized delay range.
- [Identify timer target unit relationship](techniques/identify-timer-target-unit-relationship.md) — Show the timer-to-service mapping and distinguish their roles.

### python venv

- [Distinguish environment activation from interpreter selection](techniques/distinguish-environment-activation-from-interpreter-selection.md) — Show direct environment interpreter invocation as a supported alternative.
- [Document virtual environment recreation over directory relocation](techniques/document-virtual-environment-recreation-over-directory-relocation.md) — Explain recreation from dependency declarations rather than promising portability.
- [Explain base interpreter inheritance boundary](techniques/explain-base-interpreter-inheritance-boundary.md) — Identify the base interpreter version and required host installation.
- [Describe system site packages opt in](techniques/describe-system-site-packages-opt-in.md) — State whether system packages are included.
- [Document virtual environment executable layout across platforms](techniques/document-virtual-environment-executable-layout-across-platforms.md) — Show platform-specific executable locations.

### python zoneinfo

- [Document IANA time zone identifier instead of fixed offset](techniques/document-iana-time-zone-identifier-instead-of-fixed-offset.md) — Use the supported regional zone identifier and explain its purpose.
- [Explain repeated local time disambiguation](techniques/explain-repeated-local-time-disambiguation.md) — Document how ambiguous local timestamps select an occurrence.
- [Publish time zone database dependency](techniques/publish-time-zone-database-dependency.md) — Identify the supported zone database source or fallback dependency.
- [Document time zone key serialization boundary](techniques/document-time-zone-key-serialization-boundary.md) — Explain whether the representation stores a key rather than frozen rules.
- [Describe time zone search path configuration](techniques/describe-time-zone-search-path-configuration.md) — Document intended data search path when customized.

### csv contract

- [Publish CSV dialect rather than extension alone](techniques/publish-csv-dialect-rather-than-extension-alone.md) — Specify delimiter, quote convention and relevant escaping.
- [Document CSV newline handling at file open](techniques/document-csv-newline-handling-at-file-open.md) — State the appropriate newline opening mode for the supported parser.
- [Distinguish CSV header names from field order](techniques/distinguish-csv-header-names-from-field-order.md) — State whether consumers use column names or positions.
- [Explain CSV missing versus empty value representation](techniques/explain-csv-missing-versus-empty-value-representation.md) — Document the project's explicit null and empty-string policy.
- [Publish CSV quoting behavior for embedded special characters](techniques/publish-csv-quoting-behavior-for-embedded-special-characters.md) — Provide a small quoted fixture and the supported parsing route.

### decimal arithmetic

- [Document decimal construction from textual amounts](techniques/document-decimal-construction-from-textual-amounts.md) — Show the supported input representation for exact decimal values.
- [Publish decimal rounding mode for output amounts](techniques/publish-decimal-rounding-mode-for-output-amounts.md) — Specify the project's rounding mode and output scale.
- [Explain decimal context precision versus displayed scale](techniques/explain-decimal-context-precision-versus-displayed-scale.md) — State calculation context and final display quantization separately.
- [Document decimal exception trap policy](techniques/document-decimal-exception-trap-policy.md) — Identify relevant traps and error handling.
- [Distinguish decimal numeric equality from representation significance](techniques/distinguish-decimal-numeric-equality-from-representation-significance.md) — Explain where significant scale matters in the application.

### geojson contract

- [Document GeoJSON coordinate axis order](techniques/document-geojson-coordinate-axis-order.md) — State the prescribed axis order and use a recognizable sample point.
- [Distinguish GeoJSON feature from geometry object](techniques/distinguish-geojson-feature-from-geometry-object.md) — Show the required top-level object and nested geometry.
- [Explain polygon exterior and interior ring roles](techniques/explain-polygon-exterior-and-interior-ring-roles.md) — Describe ring ordering and closure expectations.
- [Document antimeridian crossing representation](techniques/document-antimeridian-crossing-representation.md) — Describe supported splitting and representation conventions.
- [Explain GeoJSON bounding box dimension ordering](techniques/explain-geojson-bounding-box-dimension-ordering.md) — Show the coordinate-axis sequence and dimension count.

### ansible check

- [Describe dry run module coverage limitations](techniques/describe-dry-run-module-coverage-limitations.md) — List relevant module support and skipped prediction boundaries.
- [Distinguish dry run prediction from actual execution evidence](techniques/distinguish-dry-run-prediction-from-actual-execution-evidence.md) — Label simulation output separately from applied-state evidence.
- [Document sensitive diff output suppression](techniques/document-sensitive-diff-output-suppression.md) — Describe where the project suppresses diffs for sensitive tasks.
