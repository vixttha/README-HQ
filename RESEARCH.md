# Research guide

Start with the [technique map](TECHNIQUE-MAP.md) and search the [existing catalog](catalog/search.md). Use this process when someone supplies repositories to research or when the library needs more evidence for a particular reader task.

1. **Define the reader task.** Record the intended audience and the outcome you want to see. Review the supplied repositories for that task.
2. **Pin each source.** Resolve the repository and revision. Record the actual README or guide, its file path, and the section or lines. Link to the commit-specific source. Record inaccessible or unavailable sources in the review log.
3. **Extract the practice.** Describe the reader problem, what the README does, and the outcome it aims for. Include project type and limits. Prefer a brief original example or a source link.
4. **Check what you can.** A source inspection supports an observed practice. An execution or navigation check supports only the result you actually observed. Record discovery, execution, and handoff separately when they apply. For execution, record the revision, environment, exact reader action, expected and observed result, and evidence link. A failed check is evidence of a failure and cannot support a success claim. Preserve the workflow run, attempt, artifact ID, and digest when they are available.
5. **Deduplicate and publish the finding.** Compare the reader problem, practice, and expected outcome with the [existing records](catalog/search.md). Add a source or alias to a matching technique. Use a [new record](TEMPLATES.md#technique-record) for a distinct practice. Use a [combination record](TEMPLATES.md#combination-record) when several techniques support one reader task, and a [preset record](TEMPLATES.md#preset-record) when a project strategy combines several reader tasks.

When bringing over an existing README HQ technique, keep its registry ID and link to the source revision used. To retire a record, set its status to `retired` and update or retire any active combinations and presets that depend on it, including presets affected indirectly through a combination. Regenerate and commit the indexes with the retirement so the retired entry moves into its archive in the same reviewed change. Use paths relative to this branch for its own documents. Use immutable links for claims about other revisions. Share only sources and evidence that can be published in this public repository.

## Research batch log template

**Reader task** [Task and audience]  
**Scope** [Repositories requested, date, and selection rationale]  
**Coverage** [Repositories requested, inspected, checked for the task, and unavailable. Report the counts independently.]

| Repository and revision | README or guide | Technique or combination ID | Finding and evidence status |
| --- | --- | --- | --- |
| [Repo and SHA] | [Pinned file and section] | [Existing or proposed ID] | [Observation, verified result, or reason review was incomplete] |

**Gaps and disagreements.** [Platforms, project types, unavailable sources, inconsistent outcomes, and checks still needed.]

## Research coverage

One cross-domain pass broadened the [technique map](TECHNIQUE-MAP.md) from 86 to 108 practices. It compared public examples and primary guidance across onboarding, configuration, recovery, verification, publishing, accessibility, localization, governance, and research data.

- Later searches for captions, page headings, collapsible sections, artifact retention, and executable examples confirmed existing practices. The map links relevant sources under those entries.
- The final search across research repositories added a data dictionary and host-readable discovery metadata. That search also surfaced reproducibility and attribution guidance already covered by earlier entries.
- The new entries describe observed documentation mechanisms and how to adapt them. Separate execution checks establish whether a practice works in a specific project.

For future saturation reviews, record which source families were searched, which plausible additions matched existing entries, and any areas left open. This approach shows what the pass covered and makes later research easier to target.

### Hardware, games, integrations, and research artifacts

A specialist pass expanded the [technique map](TECHNIQUE-MAP.md) from 108 to 120 practices. It compared OSHWA and QMK guidance, game READMEs and control accessibility guidance, service sandboxes, GitHub Actions documentation, teaching material, and scientific artifact evaluation guides.

- The hardware and games sources contributed parts lists, revision-specific firmware, editable design files, control mapping, separately distributed assets, and saved-data compatibility.
- Service and automation documentation contributed sandbox setup, caller permissions, and examples of downstream consumers. Research and teaching sources contributed separate smoke and full runs, reproducible claim mapping, and exercises with worked solutions.
- The closing cross-check revisited keyboard setup, game launch, action inputs and outputs, lesson structure, and Markdown rendering. Those examples fit techniques already in the map. The map retains useful source links under those entries.

The result records qualitative coverage of the public sources surveyed. A statistical completeness estimate would require a defined corpus and independent classification.

### APIs, service startup, file conversion, and accessible examples

A focused pass expanded the [technique map](TECHNIQUE-MAP.md) from 120 to 134 practices. The sources included API standards and consumer guides, container quickstarts, extension activation reference, file-conversion documentation, asset inventories, notebook hosts, and accessibility testing guidance.

- The API sources covered versioned interface contracts, reusable request collections, page traversal, automatic retries, event delivery, and replacement timelines for deprecated interfaces.
- The other sources covered local service addresses and readiness, extension activation, conversion fidelity, published asset names, notebook preview and execution links, labels that communicate without color, and keyboard checks on rendered READMEs.
- Closing checks in Microsoft’s API docs, Docker labs, Material Icons, W3C accessibility guidance, and GitHub notebook documentation produced further examples of these mechanisms. The map records concrete examples under the relevant entries.

This pass used source comparison and deduplication. The count describes documented practices in the map and supports a qualitative judgment about diminishing returns within the sampled source families.

### Installation, upgrades, and recovery

The operational pass expanded the [technique map](TECHNIQUE-MAP.md) from 134 to 144 practices. It examined package naming, optional features, connected and offline installation, upgrade preflight and component order, state locations, restoration, concurrent writes, diagnostic sharing, and uninstall.

Five follow-up documents yielded additional examples for existing entries. The matching entries were:

| Follow-up source | Matching technique |
| --- | --- |
| [pip download](https://pip.pypa.io/en/stable/cli/pip_download/) | Prepare an offline install. |
| [npm optional dependencies](https://docs.npmjs.com/cli/v11/configuring-npm/package-json#optionaldependencies) | Explain optional capabilities and dependency behavior. |
| [SQLite WAL](https://sqlite.org/wal.html#concurrency) | Document concurrent writers. |
| [Helm upgrade](https://helm.sh/docs/helm/helm_upgrade/) | Preview changes before applying them. |
| [Borg quickstart](https://borgbackup.readthedocs.io/en/master/quickstart.html) | Check a restore to a separate destination. |

[Zenodo’s version-specific records](https://help.zenodo.org/docs/deposit/manage-versions/) also support the existing citation instructions. These matches document diminishing returns in the operational sample. They give an observed result for these documents and leave broader completeness unmeasured.

### Datasets, models, and research reproduction

This pass expanded the [technique map](TECHNIQUE-MAP.md) from 144 to 159 entries. That total includes 149 research entries and 10 linked catalog records. The new techniques cover data interpretation and lineage, authorized access, model selection, evaluation, and verification of reported results.

The follow-up sweep compared eight documents to the draft map. They supplied examples or refinements for practices already represented.

| Follow-up source | Matching technique |
| --- | --- |
| [W3C DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) | State dataset coverage and identify versions. |
| [scikit-learn GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) | Explain splits and the grouping of related observations. |
| [DVC pipeline definition](https://doc.dvc.org/user-guide/pipelines/defining-pipelines) | Trace source inputs and scripts to derived outputs. |
| [PhysioNet MIMIC-IV release access](https://physionet.org/content/mimiciv/2.0/) | Explain the authorized route to restricted inputs. |
| [MLPerf Endpoints divisions and scenarios](https://docs.mlcommons.org/endpoints-submission-docs/understand/divisions-and-scenarios/) | Label results by comparable evaluation rules. |
| [Google model evaluation guidance](https://developers.google.com/machine-learning/crash-course/fairness/evaluating-for-bias) | Break down results by meaningful groups. |
| [PyTorch numerical accuracy](https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html) | State the conditions under which rerun outputs can vary. |
| [World Bank reproducibility FAQ](https://worldbank.github.io/wb-reproducible-research-repository/reproducibility_FAQs.html) | Map reported claims to reproduction evidence and identify which runs used restricted inputs. |

The [USGS data-quality guidance](https://www.usgs.gov/data-management/documenting-data-quality-considerations) exposed one more task, explaining uncertainty in the published observations themselves. A final cross-check matched [NIST measurement reporting](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty) to that new technique, [Hugging Face model cards](https://huggingface.co/docs/hub/model-cards) to variant identification, [USGS process documentation](https://www.usgs.gov/data-management/process) to data lineage, and [OpenML benchmarking suites](https://docs.openml.org/benchmark/) to split documentation and benchmark comparability.

The final four cross-checks yielded zero further techniques. These sources addressed specific gaps in this sample. Estimating broader coverage would require a defined corpus and a separate holdout review.

### Expansion candidate

The 15 previously unrecorded research candidates now have learning records, with the original source leads preserved. Three additional practices cover support lifetime, container image identity and public API boundaries. Source leads are marked unverified unless the exact practice was observed in a pinned source. Four existing records now include observations from the README HQ and Code Stack homepages. See [project examples](examples/README.md) for the inspected revisions and boundaries. No broad saturation or execution claim is made.

## v0.1.11 maintenance review

The historical roster remains at 1,000 IDs, including 3 retired duplicates. All IDs and metadata were reconciled; exact semantic equivalence was confirmed only for the three named replacements. Source review covered 18 additional reference notes; other source leads remain unverified. No target-specific execution or exhaustive semantic clearance is asserted. Standalone reuse terms remain unresolved pending an explicit owner license decision.

### Combination integration candidates (not new records)

820 active technique IDs are not directly referenced by a combination or preset. The table groups representative candidates by their first subject tag; select only those matching an actual target task. The existing 107 combinations and 31 presets remain unchanged.

| Subject | Unreferenced active IDs | Examples |
| --- | ---: | --- |
| accessibility | 10 | [Avoid a visual-only legend](techniques/avoid-a-visual-only-legend.md) · [Describe an image-linked destination](techniques/describe-an-image-linked-destination.md) · [Describe the meaning of a symbolic icon](techniques/describe-the-meaning-of-a-symbolic-icon.md) |
| blender-assets | 10 | [Describe asset preview generation](techniques/describe-asset-preview-generation.md) · [Describe dependency collection for handoff](techniques/describe-dependency-collection-for-handoff.md) · [Distinguish linked and appended asset ownership](techniques/distinguish-linked-and-appended-asset-ownership.md) |
| browser-testing | 10 | [Distinguish browser setup project and reader journey](techniques/distinguish-browser-setup-project-and-reader-journey.md) · [Distinguish retried success from first-attempt success](techniques/distinguish-retried-success-from-first-attempt-success.md) · [Document authenticated browser state reuse](techniques/document-authenticated-browser-state-reuse.md) |
| cli-search | 10 | [Distinguish a no-match result from a search failure](techniques/distinguish-a-no-match-result-from-a-search-failure.md) · [Document case-matching policy](techniques/document-case-matching-policy.md) · [Document input encoding selection](techniques/document-input-encoding-selection.md) |
| code-presentation | 10 | [Distinguish command grammar from executable input](techniques/distinguish-command-grammar-from-executable-input.md) · [Distinguish environment assignment from command arguments](techniques/distinguish-environment-assignment-from-command-arguments.md) · [Document option scope before and after a subcommand](techniques/document-option-scope-before-and-after-a-subcommand.md) |
| dataset-processing | 10 | [Distinguish dataset cache footprint from source size](techniques/distinguish-dataset-cache-footprint-from-source-size.md) · [Distinguish dataset streaming from materialized loading](techniques/distinguish-dataset-streaming-from-materialized-loading.md) · [Document batch transform cardinality](techniques/document-batch-transform-cardinality.md) |
| docs-publication | 10 | [Distinguish documentation source and published site output](techniques/distinguish-documentation-source-and-published-site-output.md) · [Distinguish preview site from public documentation](techniques/distinguish-preview-site-from-public-documentation.md) · [Document documentation deployment failure location](techniques/document-documentation-deployment-failure-location.md) |
| electronics | 10 | [Distinguish component tolerance from nominal rating](techniques/distinguish-component-tolerance-from-nominal-rating.md) · [Document board test points and observation scope](techniques/document-board-test-points-and-observation-scope.md) · [Document grounding and reference requirements](techniques/document-grounding-and-reference-requirements.md) |
| embedded | 10 | [Describe hardware absence diagnostics](techniques/describe-hardware-absence-diagnostics.md) · [Describe hardware measurement calibration inputs](techniques/describe-hardware-measurement-calibration-inputs.md) · [Distinguish generated hardware configuration from source inputs](techniques/distinguish-generated-hardware-configuration-from-source-inputs.md) |
| game-export | 10 | [Distinguish debug and release export behavior](techniques/distinguish-debug-and-release-export-behavior.md) · [Document content pack loading order](techniques/document-content-pack-loading-order.md) · [Document export preset identity](techniques/document-export-preset-identity.md) |
| git-dependencies | 10 | [Distinguish submodule checkout from source modification](techniques/distinguish-submodule-checkout-from-source-modification.md) · [Document external object retention limitations](techniques/document-external-object-retention-limitations.md) · [Document large-object retrieval requirements](techniques/document-large-object-retrieval-requirements.md) |
| git-workspaces | 10 | [Describe safe worktree removal boundaries](techniques/describe-safe-worktree-removal-boundaries.md) · [Distinguish sparse omission from missing tracked files](techniques/distinguish-sparse-omission-from-missing-tracked-files.md) · [Document branch checkout exclusivity](techniques/document-branch-checkout-exclusivity.md) |
| go-modules | 10 | [Distinguish module cache from vendored sources](techniques/distinguish-module-cache-from-vendored-sources.md) · [Document major-version import paths](techniques/document-major-version-import-paths.md) · [Document module exclusion behavior](techniques/document-module-exclusion-behavior.md) |
| information-design | 10 | [Define the meaning of unavailable table cells](techniques/define-the-meaning-of-unavailable-table-cells.md) · [Identify row scope in complex matrices](techniques/identify-row-scope-in-complex-matrices.md) · [Introduce the decision a table supports](techniques/introduce-the-decision-a-table-supports.md) |
| internationalization | 10 | [Distinguish content language from formatting locale](techniques/distinguish-content-language-from-formatting-locale.md) · [Distinguish localized UI labels from stable configuration keys](techniques/distinguish-localized-ui-labels-from-stable-configuration-keys.md) · [Document language fallback order](techniques/document-language-fallback-order.md) |
| metrics | 10 | [Distinguish absent and zero metric values](techniques/distinguish-absent-and-zero-metric-values.md) · [Distinguish alert condition from incident conclusion](techniques/distinguish-alert-condition-from-incident-conclusion.md) · [Distinguish counters from gauges in examples](techniques/distinguish-counters-from-gauges-in-examples.md) |
| ml-reproducibility | 10 | [Distinguish deterministic execution from cross-platform equivalence](techniques/distinguish-deterministic-execution-from-cross-platform-equivalence.md) · [Document algorithm selection performance tradeoff](techniques/document-algorithm-selection-performance-tradeoff.md) · [Document mixed precision execution mode](techniques/document-mixed-precision-execution-mode.md) |
| postgresql | 10 | [Describe selected backup archive format](techniques/describe-selected-backup-archive-format.md) · [Distinguish logical dump from physical backup](techniques/distinguish-logical-dump-from-physical-backup.md) · [Distinguish replication from independent backup](techniques/distinguish-replication-from-independent-backup.md) |
| python-packaging | 10 | [Distinguish build backend from package runtime](techniques/distinguish-build-backend-from-package-runtime.md) · [Distinguish distribution name from namespace package structure](techniques/distinguish-distribution-name-from-namespace-package-structure.md) · [Distinguish optional extras from mandatory dependencies](techniques/distinguish-optional-extras-from-mandatory-dependencies.md) |
| repository-discovery | 10 | [Align repository short description with actual purpose](techniques/align-repository-short-description-with-actual-purpose.md) · [Distinguish repository fork identity from upstream identity](techniques/distinguish-repository-fork-identity-from-upstream-identity.md) · [Distinguish repository identity from owner profile](techniques/distinguish-repository-identity-from-owner-profile.md) |
| rust-packaging | 10 | [Describe incompatible feature selections](techniques/describe-incompatible-feature-selections.md) · [Document Cargo additive feature composition](techniques/document-cargo-additive-feature-composition.md) · [Document feature-dependent public API surface](techniques/document-feature-dependent-public-api-surface.md) |
| security-logging | 10 | [Distinguish security event occurrence from ingestion time](techniques/distinguish-security-event-occurrence-from-ingestion-time.md) · [Document audit log actor identity scope](techniques/document-audit-log-actor-identity-scope.md) · [Document log access role boundaries](techniques/document-log-access-role-boundaries.md) |
| session-security | 10 | [Describe session recovery after credential changes](techniques/describe-session-recovery-after-credential-changes.md) · [Distinguish session cookie transport protections](techniques/distinguish-session-cookie-transport-protections.md) · [Document authentication state boundaries between origins](techniques/document-authentication-state-boundaries-between-origins.md) |
| shell-integration | 10 | [Distinguish a shell plugin from its underlying tool](techniques/distinguish-a-shell-plugin-from-its-underlying-tool.md) · [Distinguish current-session and future-session activation](techniques/distinguish-current-session-and-future-session-activation.md) · [Document binding conflicts and override behavior](techniques/document-binding-conflicts-and-override-behavior.md) |
| sqlite | 10 | [Document database maintenance side effects](techniques/document-database-maintenance-side-effects.md) · [Document database read-only opening behavior](techniques/document-database-read-only-opening-behavior.md) · [Document the effective database journal mode](techniques/document-the-effective-database-journal-mode.md) |
| telemetry | 10 | [Distinguish instrumentation and telemetry export](techniques/distinguish-instrumentation-and-telemetry-export.md) · [Distinguish observability signal purposes](techniques/distinguish-observability-signal-purposes.md) · [Document correlation identifiers in reader support routes](techniques/document-correlation-identifiers-in-reader-support-routes.md) |
| test-design | 10 | [Describe fixture teardown responsibility](techniques/describe-fixture-teardown-responsibility.md) · [Document test collection versus execution](techniques/document-test-collection-versus-execution.md) · [Document test configuration override location](techniques/document-test-configuration-override-location.md) |
| workflow-ci | 10 | [Distinguish workflow job output from an artifact](techniques/distinguish-workflow-job-output-from-an-artifact.md) · [Document allowed-failure matrix entries](techniques/document-allowed-failure-matrix-entries.md) · [Document reusable workflow input contracts](techniques/document-reusable-workflow-input-contracts.md) |
| writing | 10 | [Clarify whether a step is repeated per item](techniques/clarify-whether-a-step-is-repeated-per-item.md) · [Disambiguate destructive and non-destructive choices](techniques/disambiguate-destructive-and-non-destructive-choices.md) · [Document a waiting state and its completion signal](techniques/document-a-waiting-state-and-its-completion-signal.md) |
| backup-systems | 9 | [Distinguish backup repository integrity from restored application readiness](techniques/distinguish-backup-repository-integrity-from-restored-application-readiness.md) · [Distinguish backup retention selection from storage reclamation](techniques/distinguish-backup-retention-selection-from-storage-reclamation.md) · [Document backup repository identity](techniques/document-backup-repository-identity.md) |
| devcontainer-lifecycle | 8 | [Describe workspace mount and working directory](techniques/describe-workspace-mount-and-working-directory.md) · [Distinguish host initialization from container setup](techniques/distinguish-host-initialization-from-container-setup.md) · [Document rebuild versus restart effects](techniques/document-rebuild-versus-restart-effects.md) |
| markdown-authoring | 8 | [Document duplicate heading anchor disambiguation](techniques/document-duplicate-heading-anchor-disambiguation.md) · [Document renderer-specific link syntax fallback](techniques/document-renderer-specific-link-syntax-fallback.md) · [Escape literal table delimiter in inline content](techniques/escape-literal-table-delimiter-in-inline-content.md) |
| wcag-interaction | 7 | [Describe noncolor indication of validation errors](techniques/describe-noncolor-indication-of-validation-errors.md) · [Document accessible authentication alternative availability](techniques/document-accessible-authentication-alternative-availability.md) · [Document accessible name alignment with visible control text](techniques/document-accessible-name-alignment-with-visible-control-text.md) |
| cmake-build | 6 | [Distinguish CMake preset inheritance from runnable presets](techniques/distinguish-cmake-preset-inheritance-from-runnable-presets.md) · [Document out of source build directory identity](techniques/document-out-of-source-build-directory-identity.md) · [Document single versus multi configuration selection](techniques/document-single-versus-multi-configuration-selection.md) |
| dotnet-deployment | 6 | [Distinguish apphost executable from portable dll launch](techniques/distinguish-apphost-executable-from-portable-dll-launch.md) · [Distinguish bundled and host-provided dotnet runtime](techniques/distinguish-bundled-and-host-provided-dotnet-runtime.md) · [Document native AOT compatibility exclusions](techniques/document-native-aot-compatibility-exclusions.md) |
| maven-dependencies | 6 | [Distinguish Maven dependency declaration from version management](techniques/distinguish-maven-dependency-declaration-from-version-management.md) · [Document dependency mediation conflict route](techniques/document-dependency-mediation-conflict-route.md) · [Document dependency scope effects on runtime classpath](techniques/document-dependency-scope-effects-on-runtime-classpath.md) |
| node-packages | 6 | [Document dual package state separation](techniques/document-dual-package-state-separation.md) · [Document module type interpretation boundary](techniques/document-module-type-interpretation-boundary.md) · [Document package self-reference scope](techniques/document-package-self-reference-scope.md) |
| npm-distribution | 6 | [Document dependency override ownership](techniques/document-dependency-override-ownership.md) · [Document optional peer absence behavior](techniques/document-optional-peer-absence-behavior.md) · [Document package distribution allowlist](techniques/document-package-distribution-allowlist.md) |
| protobuf-schema | 6 | [Distinguish absent from default-valued scalar fields](techniques/distinguish-absent-from-default-valued-scalar-fields.md) · [Document mutually exclusive message alternatives](techniques/document-mutually-exclusive-message-alternatives.md) · [Document reservation of removed schema fields](techniques/document-reservation-of-removed-schema-fields.md) |
| actions-cache | 5 | [Distinguish cache version metadata from user cache key](techniques/distinguish-cache-version-metadata-from-user-cache-key.md) · [Document cache accessibility across branch scopes](techniques/document-cache-accessibility-across-branch-scopes.md) · [Explain cache save after successful job boundary](techniques/explain-cache-save-after-successful-job-boundary.md) |
| actions-matrix | 5 | [Distinguish matrix parallel limit from total job count](techniques/distinguish-matrix-parallel-limit-from-total-job-count.md) · [Document matrix include expansion effects](techniques/document-matrix-include-expansion-effects.md) · [Explain dynamic matrix input producer contract](techniques/explain-dynamic-matrix-input-producer-contract.md) |
| changelog | 5 | [Categorize user facing change intent](techniques/categorize-user-facing-change-intent.md) · [Document changelog withdrawn release notation](techniques/document-changelog-withdrawn-release-notation.md) · [Link changelog version comparison ranges](techniques/link-changelog-version-comparison-ranges.md) |
| compose-networking | 5 | [Document compose project identity isolation](techniques/document-compose-project-identity-isolation.md) · [Document network membership as connectivity prerequisite](techniques/document-network-membership-as-connectivity-prerequisite.md) · [Document published versus container port mapping](techniques/document-published-versus-container-port-mapping.md) |
| conventional-commits | 5 | [Distinguish breaking change footer from ordinary description](techniques/distinguish-breaking-change-footer-from-ordinary-description.md) · [Document commit type to release automation mapping](techniques/document-commit-type-to-release-automation-mapping.md) · [Document squash message as release analysis input](techniques/document-squash-message-as-release-analysis-input.md) |
| csv-contract | 5 | [Distinguish CSV header names from field order](techniques/distinguish-csv-header-names-from-field-order.md) · [Document CSV newline handling at file open](techniques/document-csv-newline-handling-at-file-open.md) · [Explain CSV missing versus empty value representation](techniques/explain-csv-missing-versus-empty-value-representation.md) |
| decimal-arithmetic | 5 | [Distinguish decimal numeric equality from representation significance](techniques/distinguish-decimal-numeric-equality-from-representation-significance.md) · [Document decimal construction from textual amounts](techniques/document-decimal-construction-from-textual-amounts.md) · [Document decimal exception trap policy](techniques/document-decimal-exception-trap-policy.md) |
| demos | 5 | [Animated micro-demo](techniques/animated-micro-demo.md) · [Captioned video walkthrough](techniques/captioned-video-walkthrough.md) · [Link both a notebook preview and a runnable notebook](techniques/link-both-a-notebook-preview-and-a-runnable-notebook.md) |
| django-production | 5 | [Document permitted host name configuration](techniques/document-permitted-host-name-configuration.md) · [Document production email delivery substitution](techniques/document-production-email-delivery-substitution.md) · [Document production settings validation invocation](techniques/document-production-settings-validation-invocation.md) |
| esp-ota | 5 | [Differentiate installed image from validated firmware](techniques/differentiate-installed-image-from-validated-firmware.md) · [Document firmware rollback eligibility](techniques/document-firmware-rollback-eligibility.md) · [Explain firmware update slot layout](techniques/explain-firmware-update-slot-layout.md) |
| geojson-contract | 5 | [Distinguish GeoJSON feature from geometry object](techniques/distinguish-geojson-feature-from-geometry-object.md) · [Document antimeridian crossing representation](techniques/document-antimeridian-crossing-representation.md) · [Document GeoJSON coordinate axis order](techniques/document-geojson-coordinate-axis-order.md) |
| git-bisect | 5 | [Describe regression search restoration procedure](techniques/describe-regression-search-restoration-procedure.md) · [Describe untestable regression search revisions](techniques/describe-untestable-regression-search-revisions.md) · [Document reproducible regression search endpoints](techniques/document-reproducible-regression-search-endpoints.md) |
| git-reflog | 5 | [Describe reflog expiration limitations](techniques/describe-reflog-expiration-limitations.md) · [Distinguish local ref movement history from commit history](techniques/distinguish-local-ref-movement-history-from-commit-history.md) · [Document reflog time selector interpretation](techniques/document-reflog-time-selector-interpretation.md) |
| github-releases | 5 | [Describe latest release designation policy](techniques/describe-latest-release-designation-policy.md) · [Differentiate release draft from published version availability](techniques/differentiate-release-draft-from-published-version-availability.md) · [Distinguish source archive from maintainer uploaded binary](techniques/distinguish-source-archive-from-maintainer-uploaded-binary.md) |
| github-rendering | 5 | [Distinguish repository file preview from complete dataset](techniques/distinguish-repository-file-preview-from-complete-dataset.md) · [Document large binary preview fallback route](techniques/document-large-binary-preview-fallback-route.md) · [Document spatial file preview support boundary](techniques/document-spatial-file-preview-support-boundary.md) |
| helm-charts | 5 | [Distinguish chart release notes from persistent docs](techniques/distinguish-chart-release-notes-from-persistent-docs.md) · [Distinguish chart version from application version](techniques/distinguish-chart-version-from-application-version.md) · [Document chart dependency version identity](techniques/document-chart-dependency-version-identity.md) |
| json-schema-object | 5 | [Describe conditional property dependencies](techniques/describe-conditional-property-dependencies.md) · [Distinguish declared properties from required properties](techniques/distinguish-declared-properties-from-required-properties.md) · [Document unknown object property handling](techniques/document-unknown-object-property-handling.md) |
| jupyter-reproduction | 5 | [Document fresh kernel execution as notebook witness](techniques/document-fresh-kernel-execution-as-notebook-witness.md) · [Document notebook execution failure policy](techniques/document-notebook-execution-failure-policy.md) · [Document notebook execution working directory](techniques/document-notebook-execution-working-directory.md) |
| kafka-consumers | 5 | [Distinguish consumer current position from committed offset](techniques/distinguish-consumer-current-position-from-committed-offset.md) · [Document consumer group as independent progress identity](techniques/document-consumer-group-as-independent-progress-identity.md) · [Document missing committed offset initial behavior](techniques/document-missing-committed-offset-initial-behavior.md) |
| kicad-fabrication | 5 | [Differentiate editable PCB source from fabrication output](techniques/differentiate-editable-pcb-source-from-fabrication-output.md) · [Distinguish fabrication from assembly deliverables](techniques/distinguish-fabrication-from-assembly-deliverables.md) · [Document drill file origin consistency](techniques/document-drill-file-origin-consistency.md) |
| kubernetes-storage | 5 | [Distinguish claim identity from bound storage identity](techniques/distinguish-claim-identity-from-bound-storage-identity.md) · [Document delayed volume binding symptom](techniques/document-delayed-volume-binding-symptom.md) · [Document storage class selection behavior](techniques/document-storage-class-selection-behavior.md) |
| onboarding | 5 | [Identify required assets distributed separately](techniques/identify-required-assets-distributed-separately.md) · [Link directly to a project-configured workspace](techniques/link-directly-to-a-project-configured-workspace.md) · [Pair the install name with the name used in code](techniques/pair-the-install-name-with-the-name-used-in-code.md) |
| orm-sessions | 5 | [Distinguish ORM flush from committed persistence](techniques/distinguish-orm-flush-from-committed-persistence.md) · [Document detached object access boundary](techniques/document-detached-object-access-boundary.md) · [Document expired ORM state after commit](techniques/document-expired-orm-state-after-commit.md) |
| python-logging | 5 | [Describe logging configuration replacement of existing loggers](techniques/describe-logging-configuration-replacement-of-existing-loggers.md) · [Distinguish logger level from handler threshold](techniques/distinguish-logger-level-from-handler-threshold.md) · [Document named logger hierarchy and propagation](techniques/document-named-logger-hierarchy-and-propagation.md) |
| python-venv | 5 | [Describe system site packages opt in](techniques/describe-system-site-packages-opt-in.md) · [Distinguish environment activation from interpreter selection](techniques/distinguish-environment-activation-from-interpreter-selection.md) · [Document virtual environment executable layout across platforms](techniques/document-virtual-environment-executable-layout-across-platforms.md) |
| python-zoneinfo | 5 | [Describe time zone search path configuration](techniques/describe-time-zone-search-path-configuration.md) · [Document IANA time zone identifier instead of fixed offset](techniques/document-iana-time-zone-identifier-instead-of-fixed-offset.md) · [Document time zone key serialization boundary](techniques/document-time-zone-key-serialization-boundary.md) |
| qgis-projections | 5 | [Describe coordinate transformation operation choice](techniques/describe-coordinate-transformation-operation-choice.md) · [Differentiate assigned and transformed coordinate systems](techniques/differentiate-assigned-and-transformed-coordinate-systems.md) · [Label map measurement units and projection scope](techniques/label-map-measurement-units-and-projection-scope.md) |
| rabbitmq-delivery | 5 | [Document acknowledgement delivery tag scope](techniques/document-acknowledgement-delivery-tag-scope.md) · [Document consumer acknowledgement timing boundary](techniques/document-consumer-acknowledgement-timing-boundary.md) · [Document consumer prefetch as in-flight work bound](techniques/document-consumer-prefetch-as-in-flight-work-bound.md) |
| react-hydration | 5 | [Distinguish server HTML availability from client hydration](techniques/distinguish-server-html-availability-from-client-hydration.md) · [Document server and client initial markup agreement](techniques/document-server-and-client-initial-markup-agreement.md) · [Document unique identifier prefix across roots](techniques/document-unique-identifier-prefix-across-roots.md) |
| service-worker | 5 | [Differentiate installed worker from controlling worker](techniques/differentiate-installed-worker-from-controlling-worker.md) · [Document worker cache version cleanup](techniques/document-worker-cache-version-cleanup.md) · [Publish service worker registration scope](techniques/publish-service-worker-registration-scope.md) |
| systemd-service | 5 | [Distinguish process startup from service readiness declaration](techniques/distinguish-process-startup-from-service-readiness-declaration.md) · [Document oneshot service active state meaning](techniques/document-oneshot-service-active-state-meaning.md) · [Document service stop timeout escalation boundary](techniques/document-service-stop-timeout-escalation-boundary.md) |
| systemd-timer | 5 | [Describe timer accuracy window](techniques/describe-timer-accuracy-window.md) · [Differentiate calendar timer from monotonic timer](techniques/differentiate-calendar-timer-from-monotonic-timer.md) · [Document randomized timer delay](techniques/document-randomized-timer-delay.md) |
| webhooks | 5 | [Describe webhook delivery attempt versus event identity](techniques/describe-webhook-delivery-attempt-versus-event-identity.md) · [Document webhook signature input preservation](techniques/document-webhook-signature-input-preservation.md) · [Explain webhook arrival order uncertainty](techniques/explain-webhook-arrival-order-uncertainty.md) |
| xarray-io | 5 | [Distinguish encoded scientific values from decoded values](techniques/distinguish-encoded-scientific-values-from-decoded-values.md) · [Document nonstandard calendar interpretation](techniques/document-nonstandard-calendar-interpretation.md) · [Explain scientific missing value encoding](techniques/explain-scientific-missing-value-encoding.md) |
| airflow-runs | 4 | [Describe explicit backfill scope](techniques/describe-explicit-backfill-scope.md) · [Differentiate DAG run result from every task result](techniques/differentiate-dag-run-result-from-every-task-result.md) · [Explain historical interval catchup behavior](techniques/explain-historical-interval-catchup-behavior.md) |
| ansible-inventory | 4 | [Distinguish static inventory from dynamic discovery](techniques/distinguish-static-inventory-from-dynamic-discovery.md) · [Document inventory group membership targeting](techniques/document-inventory-group-membership-targeting.md) · [Document inventory host alias versus connection address](techniques/document-inventory-host-alias-versus-connection-address.md) |
| cmake-cross | 4 | [Distinguish build host from compilation target](techniques/distinguish-build-host-from-compilation-target.md) · [Document cross build staging versus runtime install paths](techniques/document-cross-build-staging-versus-runtime-install-paths.md) · [Document cross compilation toolchain selection](techniques/document-cross-compilation-toolchain-selection.md) |
| codespaces | 4 | [Distinguish prebuild freshness from source freshness](techniques/distinguish-prebuild-freshness-from-source-freshness.md) · [Document prebuild resource tradeoffs](techniques/document-prebuild-resource-tradeoffs.md) · [Explain fallback when prebuild is unavailable](techniques/explain-fallback-when-prebuild-is-unavailable.md) |
| css-cascade | 4 | [Differentiate selector specificity from earlier cascade decisions](techniques/differentiate-selector-specificity-from-earlier-cascade-decisions.md) · [Document source order tie resolution](techniques/document-source-order-tie-resolution.md) · [Document stylesheet origin precedence assumptions](techniques/document-stylesheet-origin-precedence-assumptions.md) |
| custom-elements | 4 | [Distinguish custom element registration from markup insertion](techniques/distinguish-custom-element-registration-from-markup-insertion.md) · [Document custom element attribute observation](techniques/document-custom-element-attribute-observation.md) · [Explain custom element connection callback recurrence](techniques/explain-custom-element-connection-callback-recurrence.md) |
| dbt-tests | 4 | [Distinguish reusable generic and bespoke data tests](techniques/distinguish-reusable-generic-and-bespoke-data-tests.md) · [Document data test warning versus failure threshold](techniques/document-data-test-warning-versus-failure-threshold.md) · [Explain failing row semantics of data tests](techniques/explain-failing-row-semantics-of-data-tests.md) |
| docker-build-cache | 4 | [Describe external build cache portability boundary](techniques/describe-external-build-cache-portability-boundary.md) · [Distinguish build cache mount from image contents](techniques/distinguish-build-cache-mount-from-image-contents.md) · [Document build context exclusion effect on cache inputs](techniques/document-build-context-exclusion-effect-on-cache-inputs.md) |
| dvc-pipeline | 4 | [Distinguish cached pipeline outputs from persistent outputs](techniques/distinguish-cached-pipeline-outputs-from-persistent-outputs.md) · [Document stage dependency invalidation boundary](techniques/document-stage-dependency-invalidation-boundary.md) · [Explain parameter key granularity in pipelines](techniques/explain-parameter-key-granularity-in-pipelines.md) |
| git-rerere | 4 | [Describe incorrect remembered resolution recovery](techniques/describe-incorrect-remembered-resolution-recovery.md) · [Distinguish reused resolution from accepted staged content](techniques/distinguish-reused-resolution-from-accepted-staged-content.md) · [Document local conflict resolution cache boundary](techniques/document-local-conflict-resolution-cache-boundary.md) |
| godot-import | 4 | [Distinguish original game assets from imported cache](techniques/distinguish-original-game-assets-from-imported-cache.md) · [Document game asset reimport triggers](techniques/document-game-asset-reimport-triggers.md) · [Explain asset import setting persistence](techniques/explain-asset-import-setting-persistence.md) |
| gradle-build | 4 | [Distinguish wrapper runtime from application java target](techniques/distinguish-wrapper-runtime-from-application-java-target.md) · [Document build wrapper bootstrap dependency](techniques/document-build-wrapper-bootstrap-dependency.md) · [Document wrapper distribution flavor selection](techniques/document-wrapper-distribution-flavor-selection.md) |
| graphql-operations | 4 | [Document GraphQL alias response key mapping](techniques/document-graphql-alias-response-key-mapping.md) · [Document GraphQL fragment applicability](techniques/document-graphql-fragment-applicability.md) · [Document GraphQL response shape from selection set](techniques/document-graphql-response-shape-from-selection-set.md) |
| html-validation | 4 | [Differentiate browser constraint checks from server validation](techniques/differentiate-browser-constraint-checks-from-server-validation.md) · [Document custom validity clearing behavior](techniques/document-custom-validity-clearing-behavior.md) · [Document form value step alignment](techniques/document-form-value-step-alignment.md) |
| http-caching | 4 | [Distinguish response storage prohibition from mandatory revalidation](techniques/distinguish-response-storage-prohibition-from-mandatory-revalidation.md) · [Document cache age versus representation freshness](techniques/document-cache-age-versus-representation-freshness.md) · [Document immutable asset URL strategy](techniques/document-immutable-asset-url-strategy.md) |
| http-validation | 4 | [Distinguish weak and strong resource validators](techniques/distinguish-weak-and-strong-resource-validators.md) · [Document entity validator reuse in conditional reads](techniques/document-entity-validator-reuse-in-conditional-reads.md) · [Document response without a representation body](techniques/document-response-without-a-representation-body.md) |
| indexeddb | 4 | [Distinguish request success from transaction completion](techniques/distinguish-request-success-from-transaction-completion.md) · [Document browser database upgrade transaction boundary](techniques/document-browser-database-upgrade-transaction-boundary.md) · [Document key path and generated key choices](techniques/document-key-path-and-generated-key-choices.md) |
| kubernetes-services | 4 | [Document service exposure type and reachability](techniques/document-service-exposure-type-and-reachability.md) · [Document service port versus target port](techniques/document-service-port-versus-target-port.md) · [Document service selector to workload relationship](techniques/document-service-selector-to-workload-relationship.md) |
| lambda-event-sources | 4 | [Describe event batch failure granularity](techniques/describe-event-batch-failure-granularity.md) · [Distinguish event source polling from direct invocation](techniques/distinguish-event-source-polling-from-direct-invocation.md) · [Explain consumer starting position for retained streams](techniques/explain-consumer-starting-position-for-retained-streams.md) |
| lambda-invocation | 4 | [Describe invocation payload encoding](techniques/describe-invocation-payload-encoding.md) · [Differentiate invocation acceptance from execution success](techniques/differentiate-invocation-acceptance-from-execution-success.md) · [Document invocation timeout ownership](techniques/document-invocation-timeout-ownership.md) |
| mkdocs-navigation | 4 | [Distinguish site navigation omission from file absence](techniques/distinguish-site-navigation-omission-from-file-absence.md) · [Document documentation plugin ordering dependency](techniques/document-documentation-plugin-ordering-dependency.md) · [Document strict docs build warning scope](techniques/document-strict-docs-build-warning-scope.md) |
| nix-flakes | 4 | [Distinguish development shell from installed artifact](techniques/distinguish-development-shell-from-installed-artifact.md) · [Document flake input lock revision inspection](techniques/document-flake-input-lock-revision-inspection.md) · [Document flake output selection by system and attribute](techniques/document-flake-output-selection-by-system-and-attribute.md) |
| oidc-deployment | 4 | [Distinguish token issuance permission from cloud authorization](techniques/distinguish-token-issuance-permission-from-cloud-authorization.md) · [Document federated credential lifetime boundary](techniques/document-federated-credential-lifetime-boundary.md) · [Document federated identity subject boundary](techniques/document-federated-identity-subject-boundary.md) |
| react-suspense | 4 | [Distinguish stale content transition from blank loading state](techniques/distinguish-stale-content-transition-from-blank-loading-state.md) · [Document boundary reset identity during navigation](techniques/document-boundary-reset-identity-during-navigation.md) · [Explain nested loading boundary reveal order](techniques/explain-nested-loading-boundary-reveal-order.md) |
| ros-nodes | 4 | [Describe namespace effects on robotics interfaces](techniques/describe-namespace-effects-on-robotics-interfaces.md) · [Differentiate node name from executable identity](techniques/differentiate-node-name-from-executable-identity.md) · [Map robot node responsibilities to graph interfaces](techniques/map-robot-node-responsibilities-to-graph-interfaces.md) |
| s3-multipart | 4 | [Distinguish multipart ETag from content checksum](techniques/distinguish-multipart-etag-from-content-checksum.md) · [Distinguish multipart upload completion from part transfer](techniques/distinguish-multipart-upload-completion-from-part-transfer.md) · [Document multipart part ordering contract](techniques/document-multipart-part-ordering-contract.md) |
| s3-versioning | 4 | [Differentiate suspended versioning from never enabled](techniques/differentiate-suspended-versioning-from-never-enabled.md) · [Document version-specific retention costs](techniques/document-version-specific-retention-costs.md) · [Explain delete marker visibility](techniques/explain-delete-marker-visibility.md) |
| semver | 4 | [Distinguish prerelease precedence from build metadata](techniques/distinguish-prerelease-precedence-from-build-metadata.md) · [Document deprecation before incompatible removal policy](techniques/document-deprecation-before-incompatible-removal-policy.md) · [Explain immutable published version content expectation](techniques/explain-immutable-published-version-content-expectation.md) |
| spdx-expressions | 4 | [Distinguish alternative license selection from cumulative obligations](techniques/distinguish-alternative-license-selection-from-cumulative-obligations.md) · [Document compound license expression grouping](techniques/document-compound-license-expression-grouping.md) · [Document custom license reference resolution](techniques/document-custom-license-reference-resolution.md) |
| unity-addressables | 4 | [Differentiate player build from addressable content build](techniques/differentiate-player-build-from-addressable-content-build.md) · [Distinguish local and remote game content availability](techniques/distinguish-local-and-remote-game-content-availability.md) · [Map addressable profile to content hosting environment](techniques/map-addressable-profile-to-content-hosting-environment.md) |
| wasm-loading | 4 | [Document streamed WebAssembly response type requirement](techniques/document-streamed-webassembly-response-type-requirement.md) · [Document WebAssembly export to host call mapping](techniques/document-webassembly-export-to-host-call-mapping.md) · [Document WebAssembly host import requirements](techniques/document-webassembly-host-import-requirements.md) |
| airflow-pools | 3 | [Document deferred task slot accounting](techniques/document-deferred-task-slot-accounting.md) · [Explain weighted pool slot consumption](techniques/explain-weighted-pool-slot-consumption.md) · [Map workflow task pools to constrained resources](techniques/map-workflow-task-pools-to-constrained-resources.md) |
| android-distribution | 3 | [Distinguish Android app bundle from directly installable APK](techniques/distinguish-android-app-bundle-from-directly-installable-apk.md) · [Document Android build variant to artifact relationship](techniques/document-android-build-variant-to-artifact-relationship.md) · [Document Android install update compatibility identity](techniques/document-android-install-update-compatibility-identity.md) |
| android-manifest | 3 | [Document build-time manifest placeholder substitution](techniques/document-build-time-manifest-placeholder-substitution.md) · [Document manifest merge contribution provenance](techniques/document-manifest-merge-contribution-provenance.md) · [Document merged manifest as effective permission inventory](techniques/document-merged-manifest-as-effective-permission-inventory.md) |
| android-signing | 3 | [Distinguish Android upload key from app signing key](techniques/distinguish-android-upload-key-from-app-signing-key.md) · [Document debug versus release signing fingerprint](techniques/document-debug-versus-release-signing-fingerprint.md) · [Document signing configuration secret location boundary](techniques/document-signing-configuration-secret-location-boundary.md) |
| ansible-check | 3 | [Describe dry run module coverage limitations](techniques/describe-dry-run-module-coverage-limitations.md) · [Distinguish dry run prediction from actual execution evidence](techniques/distinguish-dry-run-prediction-from-actual-execution-evidence.md) · [Document sensitive diff output suppression](techniques/document-sensitive-diff-output-suppression.md) |
| ansible-variables | 3 | [Distinguish role defaults from role internal variables](techniques/distinguish-role-defaults-from-role-internal-variables.md) · [Document extra variable override scope](techniques/document-extra-variable-override-scope.md) · [Document host versus group variable specificity](techniques/document-host-versus-group-variable-specificity.md) |
| browser-cross-origin | 3 | [Distinguish browser origin policy failure from server rejection](techniques/distinguish-browser-origin-policy-failure-from-server-rejection.md) · [Document browser preflight request expectations](techniques/document-browser-preflight-request-expectations.md) · [Document readable cross-origin response headers](techniques/document-readable-cross-origin-response-headers.md) |
| codespaces-network | 3 | [Explain forwarded port visibility](techniques/explain-forwarded-port-visibility.md) · [Separate local listening address from forwarded URL](techniques/separate-local-listening-address-from-forwarded-url.md) · [Specify browser callback host for remote development](techniques/specify-browser-callback-host-for-remote-development.md) |
| codespaces-secrets | 3 | [Describe workspace secret availability timing](techniques/describe-workspace-secret-availability-timing.md) · [Differentiate workspace secrets from automation secrets](techniques/differentiate-workspace-secrets-from-automation-secrets.md) · [List workspace secret names without values](techniques/list-workspace-secret-names-without-values.md) |
| compose-profiles | 3 | [Document combined profile activation](techniques/document-combined-profile-activation.md) · [Document profile dependent service activation](techniques/document-profile-dependent-service-activation.md) · [Explain targeted profiled service activation](techniques/explain-targeted-profiled-service-activation.md) |
| compose-storage | 3 | [Distinguish host bind mount from managed volume](techniques/distinguish-host-bind-mount-from-managed-volume.md) · [Document explicit volume name across project copies](techniques/document-explicit-volume-name-across-project-copies.md) · [Document externally managed compose volume requirement](techniques/document-externally-managed-compose-volume-requirement.md) |
| composer-autoload | 3 | [Distinguish production and development autoload mappings](techniques/distinguish-production-and-development-autoload-mappings.md) · [Document authoritative classmap discovery limitation](techniques/document-authoritative-classmap-discovery-limitation.md) · [Document autoload regeneration after mapping change](techniques/document-autoload-regeneration-after-mapping-change.md) |
| composer-platform | 3 | [Distinguish simulated Composer platform from actual interpreter](techniques/distinguish-simulated-composer-platform-from-actual-interpreter.md) · [Document PHP CLI versus web process extension availability](techniques/document-php-cli-versus-web-process-extension-availability.md) · [Document PHP extension prerequisites as platform requirements](techniques/document-php-extension-prerequisites-as-platform-requirements.md) |
| conda-environments | 3 | [Document environment activation identity in examples](techniques/document-environment-activation-identity-in-examples.md) · [Document requested environment dependencies versus resolved inventory](techniques/document-requested-environment-dependencies-versus-resolved-inventory.md) · [Separate portable environment specification from exact platform export](techniques/separate-portable-environment-specification-from-exact-platform-export.md) |
| coverage-branch | 3 | [Differentiate executed statements from traversed branches](techniques/differentiate-executed-statements-from-traversed-branches.md) · [Document structurally partial branch treatment](techniques/document-structurally-partial-branch-treatment.md) · [Explain branch report missing destination notation](techniques/explain-branch-report-missing-destination-notation.md) |
| coverage-context | 3 | [Attribute coverage to execution context](techniques/attribute-coverage-to-execution-context.md) · [Distinguish static and dynamic coverage context](techniques/distinguish-static-and-dynamic-coverage-context.md) · [Document coverage context retention when merging](techniques/document-coverage-context-retention-when-merging.md) |
| dbt-history | 3 | [Differentiate current state model from historical snapshot](techniques/differentiate-current-state-model-from-historical-snapshot.md) · [Document historical row validity intervals](techniques/document-historical-row-validity-intervals.md) · [Explain incremental rebuild equivalence expectations](techniques/explain-incremental-rebuild-equivalence-expectations.md) |
| docusaurus-versioning | 3 | [Document documentation version retirement effects](techniques/document-documentation-version-retirement-effects.md) · [Document unreleased docs source versus released snapshot](techniques/document-unreleased-docs-source-versus-released-snapshot.md) · [Document version-specific sidebar snapshot](techniques/document-version-specific-sidebar-snapshot.md) |
| electron-packaging | 3 | [Distinguish development desktop runtime from packaged launch](techniques/distinguish-development-desktop-runtime-from-packaged-launch.md) · [Distinguish packaged application from platform installer](techniques/distinguish-packaged-application-from-platform-installer.md) · [Document packaging target architecture per installer](techniques/document-packaging-target-architecture-per-installer.md) |
| electron-updates | 3 | [Document desktop update check versus installation state](techniques/document-desktop-update-check-versus-installation-state.md) · [Document desktop update feed target identity](techniques/document-desktop-update-feed-target-identity.md) · [Document differential update fallback expectation](techniques/document-differential-update-fallback-expectation.md) |
| gradle-cache | 3 | [Distinguish cached configuration from cached task outputs](techniques/distinguish-cached-configuration-from-cached-task-outputs.md) · [Document configuration cache compatibility boundary](techniques/document-configuration-cache-compatibility-boundary.md) · [Document configuration cache invalidation inputs](techniques/document-configuration-cache-invalidation-inputs.md) |
| gradle-dependencies | 3 | [Document dependency lock coverage by configuration](techniques/document-dependency-lock-coverage-by-configuration.md) · [Document missing lock state failure interpretation](techniques/document-missing-lock-state-failure-interpretation.md) · [Separate intentional lock refresh from ordinary build](techniques/separate-intentional-lock-refresh-from-ordinary-build.md) |
| grpc-contracts | 3 | [Distinguish transport success from RPC application status](techniques/distinguish-transport-success-from-rpc-application-status.md) · [Document retry level for RPC failures](techniques/document-retry-level-for-rpc-failures.md) · [Document RPC error detail compatibility](techniques/document-rpc-error-detail-compatibility.md) |
| grpc-lifecycle | 3 | [Document caller deadline budget](techniques/document-caller-deadline-budget.md) · [Document cancellation versus rollback guarantee](techniques/document-cancellation-versus-rollback-guarantee.md) · [Document downstream deadline propagation scope](techniques/document-downstream-deadline-propagation-scope.md) |
| http-negotiation | 3 | [Document cache variation by request headers](techniques/document-cache-variation-by-request-headers.md) · [Document requested versus actual representation type](techniques/document-requested-versus-actual-representation-type.md) · [Document unsupported representation negotiation behavior](techniques/document-unsupported-representation-negotiation-behavior.md) |
| http-ranges | 3 | [Distinguish requested and returned byte ranges](techniques/distinguish-requested-and-returned-byte-ranges.md) · [Document byte range support discovery](techniques/document-byte-range-support-discovery.md) · [Document resume behavior when resource changes](techniques/document-resume-behavior-when-resource-changes.md) |
| hypothesis-replay | 3 | [Distinguish generated case cache from durable regression fixture](techniques/distinguish-generated-case-cache-from-durable-regression-fixture.md) · [Explain replay token version dependence](techniques/explain-replay-token-version-dependence.md) · [Preserve minimized property test counterexample](techniques/preserve-minimized-property-test-counterexample.md) |
| idempotent-api | 3 | [Document idempotency key operation identity](techniques/document-idempotency-key-operation-identity.md) · [Explain changed request parameters with reused keys](techniques/explain-changed-request-parameters-with-reused-keys.md) · [Publish idempotency retention boundary](techniques/publish-idempotency-retention-boundary.md) |
| json-schema-annotations | 3 | [Distinguish schema default annotation from automatic assignment](techniques/distinguish-schema-default-annotation-from-automatic-assignment.md) · [Label illustrative schema examples as nonexhaustive](techniques/label-illustrative-schema-examples-as-nonexhaustive.md) · [Separate read only schema annotation from access enforcement](techniques/separate-read-only-schema-annotation-from-access-enforcement.md) |
| json-schema-composition | 3 | [Distinguish exclusive and inclusive schema alternatives](techniques/distinguish-exclusive-and-inclusive-schema-alternatives.md) · [Document negated schema exclusions](techniques/document-negated-schema-exclusions.md) · [Explain intersection rather than schema inheritance](techniques/explain-intersection-rather-than-schema-inheritance.md) |
| kubernetes-policy | 3 | [Distinguish ingress and egress isolation](techniques/distinguish-ingress-and-egress-isolation.md) · [Document additive network policy allowances](techniques/document-additive-network-policy-allowances.md) · [Document network policy enforcement prerequisite](techniques/document-network-policy-enforcement-prerequisite.md) |
| lambda-alias | 3 | [Describe alias traffic weight semantics](techniques/describe-alias-traffic-weight-semantics.md) · [Distinguish alias rollback from data rollback](techniques/distinguish-alias-rollback-from-data-rollback.md) · [Expose executed function revision in diagnostics](techniques/expose-executed-function-revision-in-diagnostics.md) |
| lambda-async | 3 | [Describe destination delivery failure observation](techniques/describe-destination-delivery-failure-observation.md) · [Distinguish failure destination from dead letter payload](techniques/distinguish-failure-destination-from-dead-letter-payload.md) · [Document event retention age boundary](techniques/document-event-retention-age-boundary.md) |
| lambda-concurrency | 3 | [Differentiate reserved concurrency from preinitialized capacity](techniques/differentiate-reserved-concurrency-from-preinitialized-capacity.md) · [Document throttling at concurrency boundaries](techniques/document-throttling-at-concurrency-boundaries.md) · [Identify account and function concurrency scopes](techniques/identify-account-and-function-concurrency-scopes.md) |
| navigation | 3 | [Give each public package its own README entry point](techniques/give-each-public-package-its-own-readme-entry-point.md) · [Language routing](techniques/language-routing.md) · [Track the source revision of translations](techniques/track-the-source-revision-of-translations.md) |
| parquet-datasets | 3 | [Document consolidated dataset metadata identity](techniques/document-consolidated-dataset-metadata-identity.md) · [Document directory partition key derivation](techniques/document-directory-partition-key-derivation.md) · [Document partition schema interpretation](techniques/document-partition-schema-interpretation.md) |
| parquet-files | 3 | [Distinguish Parquet row group from complete file](techniques/distinguish-parquet-row-group-from-complete-file.md) · [Document physical versus logical data type interpretation](techniques/document-physical-versus-logical-data-type-interpretation.md) · [Document selected-column projection coverage](techniques/document-selected-column-projection-coverage.md) |
| project-scope | 3 | [Disclose telemetry defaults and controls](techniques/disclose-telemetry-defaults-and-controls.md) · [Explain how to choose an update channel](techniques/explain-how-to-choose-an-update-channel.md) · [Status badges](techniques/status-badges.md) |
| python-argparse | 3 | [Document CLI long option abbreviation policy](techniques/document-cli-long-option-abbreviation-policy.md) · [Document repeatable CLI option accumulation](techniques/document-repeatable-cli-option-accumulation.md) · [Explain CLI argument file expansion](techniques/explain-cli-argument-file-expansion.md) |
| readthedocs-build | 3 | [Document hosted docs dependency installation inputs](techniques/document-hosted-docs-dependency-installation-inputs.md) · [Document hosted documentation builder image identity](techniques/document-hosted-documentation-builder-image-identity.md) · [Document hosted documentation job override scope](techniques/document-hosted-documentation-job-override-scope.md) |
| readthedocs-versioning | 3 | [Distinguish hidden documentation version from inaccessible version](techniques/distinguish-hidden-documentation-version-from-inaccessible-version.md) · [Document default documentation redirect selection](techniques/document-default-documentation-redirect-selection.md) · [Document source ref to hosted version slug mapping](techniques/document-source-ref-to-hosted-version-slug-mapping.md) |
| redis-eviction | 3 | [Distinguish expiration from memory-pressure eviction](techniques/distinguish-expiration-from-memory-pressure-eviction.md) · [Document cache capacity refusal behavior](techniques/document-cache-capacity-refusal-behavior.md) · [Document eligibility boundary for memory eviction](techniques/document-eligibility-boundary-for-memory-eviction.md) |
| redis-expiration | 3 | [Distinguish persistent key from absent key in lifetime results](techniques/distinguish-persistent-key-from-absent-key-in-lifetime-results.md) · [Document key replacement effect on expiration](techniques/document-key-replacement-effect-on-expiration.md) · [Document remaining key lifetime inspection](techniques/document-remaining-key-lifetime-inspection.md) |
| redis-persistence | 3 | [Document configured data-loss window assumption](techniques/document-configured-data-loss-window-assumption.md) · [Document snapshot and append-log persistence artifacts](techniques/document-snapshot-and-append-log-persistence-artifacts.md) · [Document startup persistence source selection](techniques/document-startup-persistence-source-selection.md) |
| rustdoc-hosting | 3 | [Document hosted API reference target selection](techniques/document-hosted-api-reference-target-selection.md) · [Document hosted reference build failure route](techniques/document-hosted-reference-build-failure-route.md) · [Document hosted reference feature set](techniques/document-hosted-reference-feature-set.md) |
| s3-signed-access | 3 | [Describe presigned URL credential lifetime ceiling](techniques/describe-presigned-url-credential-lifetime-ceiling.md) · [Distinguish upload and download signed operations](techniques/distinguish-upload-and-download-signed-operations.md) · [Label presigned URLs as sensitive capabilities](techniques/label-presigned-urls-as-sensitive-capabilities.md) |
| sphinx-autodoc | 3 | [Distinguish generated reference signature from stable public signature](techniques/distinguish-generated-reference-signature-from-stable-public-signature.md) · [Document API reference import side effects during docs build](techniques/document-api-reference-import-side-effects-during-docs-build.md) · [Document mocked import coverage in generated API reference](techniques/document-mocked-import-coverage-in-generated-api-reference.md) |
| sphinx-links | 3 | [Disambiguate local and external reference targets](techniques/disambiguate-local-and-external-reference-targets.md) · [Document external documentation inventory version](techniques/document-external-documentation-inventory-version.md) · [Document offline cross-reference inventory dependency](techniques/document-offline-cross-reference-inventory-dependency.md) |
| github-diagrams | 2 | [Check diagram renderer version before using advanced syntax](techniques/check-diagram-renderer-version-before-using-advanced-syntax.md) · [Distinguish inline diagram source from generated image artifact](techniques/distinguish-inline-diagram-source-from-generated-image-artifact.md) |
| graphql-mutations | 2 | [Document multi-field mutation partial-effect boundary](techniques/document-multi-field-mutation-partial-effect-boundary.md) · [Document mutation return selection as confirmation](techniques/document-mutation-return-selection-as-confirmation.md) |
| jupyter-trust | 2 | [Document notebook output trust boundary](techniques/document-notebook-output-trust-boundary.md) · [Separate notebook source review from execution authorization](techniques/separate-notebook-source-review-from-execution-authorization.md) |
| lambda-versions | 2 | [Distinguish unpublished function from published revision](techniques/distinguish-unpublished-function-from-published-revision.md) · [Document version snapshot coverage](techniques/document-version-snapshot-coverage.md) |
| rabbitmq-dead-letter | 2 | [Document dead letter reason inspection](techniques/document-dead-letter-reason-inspection.md) · [Document dead letter routing destination](techniques/document-dead-letter-routing-destination.md) |
| schema-dialect | 2 | [Distinguish custom schema vocabulary support from general validation](techniques/distinguish-custom-schema-vocabulary-support-from-general-validation.md) · [Publish JSON Schema dialect identifier](techniques/publish-json-schema-dialect-identifier.md) |
| wcag-focus | 2 | [Record focus visibility at zoomed layouts](techniques/record-focus-visibility-at-zoomed-layouts.md) · [Show keyboard focus visibility under fixed overlays](techniques/show-keyboard-focus-visibility-under-fixed-overlays.md) |
| wcag-status | 2 | [Distinguish status announcement from dialog focus movement](techniques/distinguish-status-announcement-from-dialog-focus-movement.md) · [Document assistive announcement of asynchronous results](techniques/document-assistive-announcement-of-asynchronous-results.md) |
| automation | 1 | [Show how to retrieve every page of results](techniques/show-how-to-retrieve-every-page-of-results.md) |
| configuration | 1 | [Explain defaults that change what readers see](techniques/explain-defaults-that-change-what-readers-see.md) |
| interfaces | 1 | [Show how another workflow consumes an output](techniques/show-how-another-workflow-consumes-an-output.md) |
| learning | 1 | [Put a practice task before its worked solution](techniques/put-a-practice-task-before-its-worked-solution.md) |
| lifecycle | 1 | [Identify the source of truth when repositories are mirrored](techniques/identify-the-source-of-truth-when-repositories-are-mirrored.md) |
| maintenance | 1 | [Show the order for upgrading multiple components](techniques/show-the-order-for-upgrading-multiple-components.md) |
| publication | 1 | [Reuse a README as the package listing](techniques/reuse-a-readme-as-the-package-listing.md) |
| troubleshooting | 1 | [Show how to activate an installed extension](techniques/show-how-to-activate-an-installed-extension.md) |

### Follow-up quality and similarity review

Replaced 199 repetitive problem statements with record-specific failure descriptions, and replaced their generic limits with domain-specific applicability and safety boundaries. The three canonical replacement records incorporate the specialist guidance. A token-weighted metadata screen compared all 496,506 unordered pairs of the 997 active techniques; four pairs exceeded the chosen lexical thresholds and were reviewed as distinct (Nix output selection versus environment/artifact distinction; scientific scaling versus missing-value encoding; asset registration versus relocation; repository feature availability versus offline capability). The screen is not a semantic proof and can miss paraphrases or parent-child overlap. Broader evidence verification remains open.

Replaced the remaining 500 generic applicability/limitation paragraphs with domain-specific boundaries across 126 subject families. These remain authored guidance, not independent execution evidence or proof of every source's applicability.

### Follow-up source reconciliation

At the v0.1.11 maintenance checkpoint, added 81 claim-specific reference notes (56 commit-pinned or fixed-standard references and 25 live or editioned references), upgraded 20 records to observed when the pinned source itself demonstrates the documented practice, and rewrote 16 target checks. 10 general/specialist relationships now explicitly distinguish their scope. Source observations are not target execution results. All other evidence classifications remain unchanged. This is partial source coverage, not verification of all 799 research records or every source lead.

### Operational evidence reconciliation

Reviewed 48 higher-risk records and added claim-specific source notes (30 commit-pinned, 11 version-scoped and 7 live references). Rewrote 48 reader checks around disposable fixtures, actual observed boundaries, and nonproduction state. Corrected the snapshot-comparison lead to the versioned restic backup guide. Evidence classifications remain unchanged for this batch: inspecting a mechanism does not execute the reader outcome. The remaining source leads and individual semantic classifications are not declared complete.

### Broader semantic screening and preset reconciliation

Broadened the weighted-token and title-containment screen across the same 496,506 active metadata pairs. Reviewed 97 candidates by title, summary and applicability descriptions. No additional certain duplicates were established; closely related mechanisms remain separate where their checks differ. This metadata screen does not prove exhaustive semantic uniqueness.

Reviewed all 31 existing presets and identified 93 conditional specialist links covering 74 distinct existing techniques (72 not directly referenced by existing ordered steps). These links are optional discovery guidance, not ordered preset steps, and are not included by `resolve`. Select only where the target meets the stated condition; read applicability and the reader check before adopting. Evidence status is not target verification. No ordered steps, record IDs, or catalog counts changed.

#### [AI model homepage](presets/preset-ai-model.md)

- [Document mixed precision execution mode](techniques/document-mixed-precision-execution-mode.md) — A model run uses varying numeric precision. Evidence: `unverified`.
- [Document model checkpoint resume coverage](techniques/document-model-checkpoint-resume-coverage.md) — A training checkpoint can contain more than model weights. Evidence: `unverified`.
- [Identify accelerator environment in reproducibility evidence](techniques/identify-accelerator-environment-in-reproducibility-evidence.md) — A numerical run executes on particular acceleration hardware and libraries. Evidence: `unverified`.

#### [API integration homepage](presets/preset-api-reference.md)

- [Document requested versus actual representation type](techniques/document-requested-versus-actual-representation-type.md) — An endpoint can respond with more than one format. Evidence: `unverified`.
- [Explain optimistic write precondition recovery](techniques/explain-optimistic-write-precondition-recovery.md) — An endpoint supports conditional writes against a resource version. Evidence: `unverified`.
- [Document idempotency key operation identity](techniques/document-idempotency-key-operation-identity.md) — An API supports retried state-changing requests. Evidence: `unverified`.

#### [BNAI-native toolkit homepage](presets/preset-bnai-native.md)

- [Document an independent branch workspace directory](techniques/document-independent-branch-workspace-directory.md) — A repository has durable branch-local development tools or knowledge workspaces. Evidence: `observed`.
- [Document branch checkout exclusivity](techniques/document-branch-checkout-exclusivity.md) — A branch may already be checked out in another worktree. Evidence: `unverified`.
- [Document worktree-specific uncommitted state](techniques/document-worktree-specific-uncommitted-state.md) — Several working directories may each contain pending edits. Evidence: `unverified`.

#### [CLI toolkit homepage](presets/preset-cli-toolkit.md)

- [Document option scope before and after a subcommand](techniques/document-option-scope-before-and-after-a-subcommand.md) — A CLI interprets options differently at different command levels. Evidence: `observed`.
- [Explain mutually exclusive command options](techniques/explain-mutually-exclusive-command-options.md) — A CLI exposes alternatives that cannot be used together. Evidence: `observed`.
- [Distinguish a no-match result from a search failure](techniques/distinguish-a-no-match-result-from-a-search-failure.md) — An automated search consumes exit status. Evidence: `unverified`.

#### [Container image strategy](presets/preset-container-image.md)

- [Document build context exclusion effect on cache inputs](techniques/document-build-context-exclusion-effect-on-cache-inputs.md) — A container build excludes unused workspace files. Evidence: `unverified`.
- [Document dependency layer ordering for build caching](techniques/document-dependency-layer-ordering-for-build-caching.md) — A container build restores dependencies before copying sources. Evidence: `unverified`.
- [Distinguish build cache mount from image contents](techniques/distinguish-build-cache-mount-from-image-contents.md) — A build uses a persistent package-manager cache. Evidence: `unverified`.

#### [Continuous deployment strategy](presets/preset-continuous-deployment.md)

- [Distinguish token issuance permission from cloud authorization](techniques/distinguish-token-issuance-permission-from-cloud-authorization.md) — A CI deployment uses workload identity federation. Evidence: `unverified`.
- [Document identity token audience agreement](techniques/document-identity-token-audience-agreement.md) — A CI job requests a token for a cloud provider. Evidence: `unverified`.
- [Distinguish matrix parallel limit from total job count](techniques/distinguish-matrix-parallel-limit-from-total-job-count.md) — A workflow constrains concurrent matrix jobs. Evidence: `unverified`.

#### [Dataset documentation homepage](presets/preset-dataset-card.md)

- [Distinguish dataset streaming from materialized loading](techniques/distinguish-dataset-streaming-from-materialized-loading.md) — A dataset is available through iterable or fully materialized access. Evidence: `unverified`.
- [Distinguish dataset cache footprint from source size](techniques/distinguish-dataset-cache-footprint-from-source-size.md) — Preparing a dataset may create additional local files. Evidence: `unverified`.
- [Document directory partition key derivation](techniques/document-directory-partition-key-derivation.md) — A dataset encodes some columns in folder paths. Evidence: `unverified`.

#### [Developer-first library homepage](presets/preset-developer-first.md)

- [Map public package subpath imports](techniques/map-public-package-subpath-imports.md) — A package exports several entry points. Evidence: `unverified`.
- [Document targeted dependency exclusion scope](techniques/document-targeted-dependency-exclusion-scope.md) — A dependency declaration excludes a conflicting transitive library. Evidence: `unverified`.
- [Document repeatable CLI option accumulation](techniques/document-repeatable-cli-option-accumulation.md) — A parser supports flags supplied multiple times. Evidence: `observed`.

#### [Evidence-first homepage](presets/preset-evidence-first.md)

- [Differentiate executed statements from traversed branches](techniques/differentiate-executed-statements-from-traversed-branches.md) — A project reports code coverage. Evidence: `unverified`.
- [Attribute coverage to execution context](techniques/attribute-coverage-to-execution-context.md) — Coverage is collected across test categories. Evidence: `unverified`.
- [Distinguish retried success from first-attempt success](techniques/distinguish-retried-success-from-first-attempt-success.md) — A browser runner automatically retries failures. Evidence: `unverified`.

#### [Flagship product homepage](presets/preset-flagship.md)

- [Document release tag target identity](techniques/document-release-tag-target-identity.md) — A release is associated with a Git tag. Evidence: `unverified`.
- [Categorize user facing change intent](techniques/categorize-user-facing-change-intent.md) — A release contains several change types. Evidence: `unverified`.
- [Document deprecation before incompatible removal policy](techniques/document-deprecation-before-incompatible-removal-policy.md) — A public feature is scheduled for removal. Evidence: `unverified`.

#### [Full-stack app homepage](presets/preset-full-stack.md)

- [Document published versus container port mapping](techniques/document-published-versus-container-port-mapping.md) — A service listens on a different internal port from its host binding. Evidence: `unverified`.
- [Differentiate browser constraint checks from server validation](techniques/differentiate-browser-constraint-checks-from-server-validation.md) — A form uses built-in HTML validation. Evidence: `unverified`.
- [Distinguish server HTML availability from client hydration](techniques/distinguish-server-html-availability-from-client-hydration.md) — Server rendering is enabled. Evidence: `unverified`.

#### [Game showcase homepage](presets/preset-game-showcase.md)

- [Distinguish debug and release export behavior](techniques/distinguish-debug-and-release-export-behavior.md) — A game can be exported in debug or release form. Evidence: `unverified`.
- [Match export templates to engine revision](techniques/match-export-templates-to-engine-revision.md) — A game build requires engine-specific export templates. Evidence: `unverified`.
- [Separate game executable from resource pack](techniques/separate-game-executable-from-resource-pack.md) — A distribution includes executable and data artifacts. Evidence: `unverified`.

#### [Hardware maker homepage](presets/preset-hardware-maker.md)

- [Name the exact embedded board target](techniques/name-the-exact-embedded-board-target.md) — Firmware examples require a particular board variant. Evidence: `unverified`.
- [Document power budget versus peripheral demand](techniques/document-power-budget-versus-peripheral-demand.md) — Attached modules draw power from a board supply. Evidence: `unverified`.
- [Separate board power input from signal voltage](techniques/separate-board-power-input-from-signal-voltage.md) — A board accepts power at one voltage and signals at another. Evidence: `unverified`.

#### [Hosted model card strategy](presets/preset-model-hosting.md)

- [Document model checkpoint resume coverage](techniques/document-model-checkpoint-resume-coverage.md) — A training checkpoint can contain more than model weights. Evidence: `unverified`.
- [Document mixed precision execution mode](techniques/document-mixed-precision-execution-mode.md) — A model run uses varying numeric precision. Evidence: `unverified`.
- [Identify accelerator environment in reproducibility evidence](techniques/identify-accelerator-environment-in-reproducibility-evidence.md) — A numerical run executes on particular acceleration hardware and libraries. Evidence: `unverified`.

#### [Kubernetes workload strategy](presets/preset-kubernetes-workload.md)

- [Document network policy enforcement prerequisite](techniques/document-network-policy-enforcement-prerequisite.md) — A cluster example relies on Kubernetes NetworkPolicy. Evidence: `unverified`.
- [Document volume access mode implications](techniques/document-volume-access-mode-implications.md) — A workload requests persistent storage with a declared access mode. Evidence: `unverified`.
- [Document service selector to workload relationship](techniques/document-service-selector-to-workload-relationship.md) — A service selects backends using labels. Evidence: `unverified`.

#### [Maintained community repository strategy](presets/preset-maintained-community.md)

- [Document repository feature availability](techniques/document-repository-feature-availability.md) — A README routes users to host-specific repository features. Evidence: `unverified`.
- [Document archived repository discovery context](techniques/document-archived-repository-discovery-context.md) — A host marks a repository as archived. Evidence: `unverified`.
- [Distinguish repository fork identity from upstream identity](techniques/distinguish-repository-fork-identity-from-upstream-identity.md) — A repository is a fork or derivative workspace. Evidence: `unverified`.

#### [Minimalist utility homepage](presets/preset-minimalist.md)

- [Document CLI long option abbreviation policy](techniques/document-cli-long-option-abbreviation-policy.md) — A command parser accepts or rejects abbreviated flags. Evidence: `observed`.
- [Explain literal versus pattern matching](techniques/explain-literal-versus-pattern-matching.md) — A search language interprets special characters. Evidence: `observed`.
- [Distinguish a no-match result from a search failure](techniques/distinguish-a-no-match-result-from-a-search-failure.md) — An automated search consumes exit status. Evidence: `unverified`.

#### [Mobile application strategy](presets/preset-mobile-app.md)

- [Distinguish Android app bundle from directly installable APK](techniques/distinguish-android-app-bundle-from-directly-installable-apk.md) — A project publishes app bundles and APK files. Evidence: `unverified`.
- [Document Android install update compatibility identity](techniques/document-android-install-update-compatibility-identity.md) — A device already has an earlier or differently signed app installed. Evidence: `unverified`.
- [Document merged manifest as effective permission inventory](techniques/document-merged-manifest-as-effective-permission-inventory.md) — A build combines manifests from several source sets and dependencies. Evidence: `unverified`.

#### [Offline dashboard strategy](presets/preset-offline-dashboard.md)

- [Separate offline fallback route from cached successful response](techniques/separate-offline-fallback-route-from-cached-successful-response.md) — A fetch strategy may return a dedicated offline page. Evidence: `unverified`.
- [Distinguish stale content transition from blank loading state](techniques/distinguish-stale-content-transition-from-blank-loading-state.md) — A UI preserves existing content during updates. Evidence: `unverified`.
- [Distinguish absent and zero metric values](techniques/distinguish-absent-and-zero-metric-values.md) — A metrics query may return no series. Evidence: `unverified`.

#### [Offline verifiable product strategy](presets/preset-offline-verifiable-product.md)

- [Document wrapper distribution integrity reference](techniques/document-wrapper-distribution-integrity-reference.md) — A project downloads a build tool via its wrapper. Evidence: `unverified`.
- [Distinguish source archive from maintainer uploaded binary](techniques/distinguish-source-archive-from-maintainer-uploaded-binary.md) — A release includes generated source bundles and explicit assets. Evidence: `unverified`.
- [Identify Git LFS pointer versus asset bytes](techniques/identify-git-lfs-pointer-versus-asset-bytes.md) — A tracked large asset may be represented by a pointer file. Evidence: `unverified`.

#### [Portfolio intelligence master strategy](presets/preset-portfolio-intelligence.md)

- [Document archived repository discovery context](techniques/document-archived-repository-discovery-context.md) — A host marks a repository as archived. Evidence: `unverified`.
- [Distinguish repository fork identity from upstream identity](techniques/distinguish-repository-fork-identity-from-upstream-identity.md) — A repository is a fork or derivative workspace. Evidence: `unverified`.
- [Document release tag target identity](techniques/document-release-tag-target-identity.md) — A release is associated with a Git tag. Evidence: `unverified`.

#### [Private-state product strategy](presets/preset-private-state-tool.md)

- [Document the effective database journal mode](techniques/document-the-effective-database-journal-mode.md) — A database configuration requests a journal mode. Evidence: `unverified`.
- [Distinguish backup repository integrity from restored application readiness](techniques/distinguish-backup-repository-integrity-from-restored-application-readiness.md) — A backup repository passes an internal check. Evidence: `unverified`.
- [Separate integrity and relationship validation](techniques/separate-integrity-and-relationship-validation.md) — A database integrity check does not cover every logical constraint. Evidence: `unverified`.

#### [Progressive web app strategy](presets/preset-progressive-web-app.md)

- [Differentiate installed worker from controlling worker](techniques/differentiate-installed-worker-from-controlling-worker.md) — A worker has been registered but may not control the current page. Evidence: `unverified`.
- [Document worker cache version cleanup](techniques/document-worker-cache-version-cleanup.md) — An offline application creates versioned caches. Evidence: `unverified`.
- [Explain blocked browser database upgrade recovery](techniques/explain-blocked-browser-database-upgrade-recovery.md) — Open tabs retain older database connections. Evidence: `unverified`.

#### [Project lifecycle intelligence strategy](presets/preset-project-lifecycle.md)

- [Differentiate release draft from published version availability](techniques/differentiate-release-draft-from-published-version-availability.md) — A release is prepared privately before publication. Evidence: `unverified`.
- [Explain immutable published version content expectation](techniques/explain-immutable-published-version-content-expectation.md) — A released version identifies distributed content. Evidence: `unverified`.
- [Distinguish local ref movement history from commit history](techniques/distinguish-local-ref-movement-history-from-commit-history.md) — A repository has local reference logs. Evidence: `unverified`.

#### [Research-grade homepage](presets/preset-research-grade.md)

- [Document fresh kernel execution as notebook witness](techniques/document-fresh-kernel-execution-as-notebook-witness.md) — A saved notebook may depend on state from earlier interactive execution. Evidence: `unverified`.
- [Document random seed coverage](techniques/document-random-seed-coverage.md) — A numerical example uses several random number generators. Evidence: `unverified`.
- [Distinguish deterministic execution from cross-platform equivalence](techniques/distinguish-deterministic-execution-from-cross-platform-equivalence.md) — A numerical run can be reproducible in one environment but differ across environments. Evidence: `unverified`.

#### [REST service strategy](presets/preset-rest-service.md)

- [Document idempotency key operation identity](techniques/document-idempotency-key-operation-identity.md) — An API supports retried state-changing requests. Evidence: `unverified`.
- [Document webhook signature input preservation](techniques/document-webhook-signature-input-preservation.md) — A webhook authenticates the incoming payload. Evidence: `unverified`.
- [Explain webhook arrival order uncertainty](techniques/explain-webhook-arrival-order-uncertainty.md) — Notifications may arrive out of sequence. Evidence: `unverified`.

#### [Software supply-chain evidence strategy](presets/preset-software-supply-chain.md)

- [Document release tag target identity](techniques/document-release-tag-target-identity.md) — A release is associated with a Git tag. Evidence: `unverified`.
- [Document wrapper distribution integrity reference](techniques/document-wrapper-distribution-integrity-reference.md) — A project downloads a build tool via its wrapper. Evidence: `unverified`.
- [Distinguish cache version metadata from user cache key](techniques/distinguish-cache-version-metadata-from-user-cache-key.md) — Cache compatibility depends on more than the visible key. Evidence: `unverified`.

#### [Stateful infrastructure deployment strategy](presets/preset-terraform-deployment.md)

- [Distinguish token issuance permission from cloud authorization](techniques/distinguish-token-issuance-permission-from-cloud-authorization.md) — A CI deployment uses workload identity federation. Evidence: `unverified`.
- [Document identity token audience agreement](techniques/document-identity-token-audience-agreement.md) — A CI job requests a token for a cloud provider. Evidence: `unverified`.
- [Document CI artifact retention window](techniques/document-ci-artifact-retention-window.md) — Evidence links depend on CI artifact retention. Evidence: `unverified`.

#### [Synchronization client strategy](presets/preset-sync-client.md)

- [Document idempotency key operation identity](techniques/document-idempotency-key-operation-identity.md) — An API supports retried state-changing requests. Evidence: `unverified`.
- [Explain webhook arrival order uncertainty](techniques/explain-webhook-arrival-order-uncertainty.md) — Notifications may arrive out of sequence. Evidence: `unverified`.
- [Explain optimistic write precondition recovery](techniques/explain-optimistic-write-precondition-recovery.md) — An endpoint supports conditional writes against a resource version. Evidence: `unverified`.

#### [Template adoption homepage](presets/preset-template-adoption.md)

- [Document repository template designation](techniques/document-repository-template-designation.md) — A host offers a template creation route. Evidence: `unverified`.
- [Document package distribution allowlist](techniques/document-package-distribution-allowlist.md) — Published npm files are selected explicitly. Evidence: `unverified`.
- [Document deprecation before incompatible removal policy](techniques/document-deprecation-before-incompatible-removal-policy.md) — A public feature is scheduled for removal. Evidence: `unverified`.

#### [Terraform module strategy](presets/preset-terraform-module.md)

- [Document release tag target identity](techniques/document-release-tag-target-identity.md) — A release is associated with a Git tag. Evidence: `unverified`.
- [Document CI artifact retention window](techniques/document-ci-artifact-retention-window.md) — Evidence links depend on CI artifact retention. Evidence: `unverified`.
- [Document identity token audience agreement](techniques/document-identity-token-audience-agreement.md) — A CI job requests a token for a cloud provider. Evidence: `unverified`.

### v0.1.11 Git mechanism evidence follow-up

Reviewed ten existing technique records against four version-specific Git manuals (rerere 2.39.0, reflog and bisect 2.50.0, worktree 2.48.0). Replaced broad leads with edition-specific links and narrow source notes; strengthened the proposed reader checks. These are manual mechanism inspections, not target execution or direct observations of README adoption, so evidence metadata stays unverified. The closely related records remain distinct: rerere recovery, acceptance and portability; reflog retention and reference history; bisect restoration and skipped revisions; worktree removal, branch exclusivity and scoped configuration. No new identities or ordered steps.

- [describe-incorrect-remembered-resolution-recovery](techniques/describe-incorrect-remembered-resolution-recovery.md)
- [describe-reflog-expiration-limitations](techniques/describe-reflog-expiration-limitations.md)
- [describe-regression-search-restoration-procedure](techniques/describe-regression-search-restoration-procedure.md)
- [describe-safe-worktree-removal-boundaries](techniques/describe-safe-worktree-removal-boundaries.md)
- [describe-untestable-regression-search-revisions](techniques/describe-untestable-regression-search-revisions.md)
- [distinguish-local-ref-movement-history-from-commit-history](techniques/distinguish-local-ref-movement-history-from-commit-history.md)
- [distinguish-reused-resolution-from-accepted-staged-content](techniques/distinguish-reused-resolution-from-accepted-staged-content.md)
- [document-branch-checkout-exclusivity](techniques/document-branch-checkout-exclusivity.md)
- [document-local-conflict-resolution-cache-boundary](techniques/document-local-conflict-resolution-cache-boundary.md)
- [document-per-worktree-configuration-scope](techniques/document-per-worktree-configuration-scope.md)

### v0.1.11 Git documentation reconciliation — second pass

Ten additional existing records received specific mechanism references and concrete proposed reader checks; one prior reflog retention note was corrected (general expiry versus earlier unreachable-entry expiry). Sources inspected: edition-specific Git worktree, bisect and revision manuals; live submodule and sparse-checkout manuals. Live references remain mutable. No execution or README adoption claim, evidence promotion, identity change, or ordered-step change. Related records remain separate where the target reader task differs (diagnosis vs selection; pin verification vs upgrade; local state vs shared metadata). Remaining families are outside this batch.

- [distinguish-sparse-omission-from-missing-tracked-files](techniques/distinguish-sparse-omission-from-missing-tracked-files.md)
- [distinguish-submodule-checkout-from-source-modification](techniques/distinguish-submodule-checkout-from-source-modification.md)
- [document-missing-submodule-content-symptom](techniques/document-missing-submodule-content-symptom.md)
- [document-pinned-submodule-commit-identity](techniques/document-pinned-submodule-commit-identity.md)
- [document-reflog-time-selector-interpretation](techniques/document-reflog-time-selector-interpretation.md)
- [document-reproducible-regression-search-endpoints](techniques/document-reproducible-regression-search-endpoints.md)
- [document-sparse-checkout-path-coverage](techniques/document-sparse-checkout-path-coverage.md)
- [document-submodule-url-resolution](techniques/document-submodule-url-resolution.md)
- [document-worktree-specific-uncommitted-state](techniques/document-worktree-specific-uncommitted-state.md)
- [explain-locked-worktree-intent](techniques/explain-locked-worktree-intent.md)

### v0.1.11 Git documentation reconciliation — third pass

Ten more existing records received specific source notes and proposed checks for Git mechanism behavior. Eight edition-specific and two live references; no new technique or evidence promotion. Distinct reader goals were preserved. No target execution is asserted. Remaining source families and wider semantic review are still open.

- [explain-recorded-merge-conflict-resolution-reuse](techniques/explain-recorded-merge-conflict-resolution-reuse.md)
- [explain-recursive-submodule-initialization](techniques/explain-recursive-submodule-initialization.md)
- [explain-reflog-locality-boundary](techniques/explain-reflog-locality-boundary.md)
- [explain-shared-git-metadata-across-worktrees](techniques/explain-shared-git-metadata-across-worktrees.md)
- [explain-submodule-update-versus-dependency-upgrade](techniques/explain-submodule-update-versus-dependency-upgrade.md)
- [identify-detached-worktree-purpose](techniques/identify-detached-worktree-purpose.md)
- [identify-linked-worktree-location-assumptions](techniques/identify-linked-worktree-location-assumptions.md)
- [publish-automated-regression-search-exit-contract](techniques/publish-automated-regression-search-exit-contract.md)
- [retain-regression-search-decision-log](techniques/retain-regression-search-decision-log.md)
- [show-nonmutating-inspection-before-ref-recovery](techniques/show-nonmutating-inspection-before-ref-recovery.md)

### v0.1.11 Git LFS and SQLite follow-up

Nine existing records received claim-specific references, distinct limits and concrete proposed reader checks: four Git LFS records (separate payload retention, retrieval requirements, selective retrieval, pointer identity) and five SQLite records (maintenance, schema inspection, connection settings, read-only access, stored version identity). Seven previously broad-only records and two records with earlier source notes were refined. All references in this batch are live, not immutable. Source material was inspected; no target execution or evidence promotion is asserted. No IDs, metadata, ordering, licensing or catalog index changed.

- [document-external-object-retention-limitations](techniques/document-external-object-retention-limitations.md)
- [document-large-object-retrieval-requirements](techniques/document-large-object-retrieval-requirements.md)
- [explain-partial-large-asset-checkout-applicability](techniques/explain-partial-large-asset-checkout-applicability.md)
- [identify-git-lfs-pointer-versus-asset-bytes](techniques/identify-git-lfs-pointer-versus-asset-bytes.md)
- [document-database-maintenance-side-effects](techniques/document-database-maintenance-side-effects.md)
- [explain-database-schema-inspection-route](techniques/explain-database-schema-inspection-route.md)
- [identify-database-connection-local-settings](techniques/identify-database-connection-local-settings.md)
- [document-database-read-only-opening-behavior](techniques/document-database-read-only-opening-behavior.md)
- [identify-the-actual-database-format-version](techniques/identify-the-actual-database-format-version.md)

### v0.1.11 SQLite family closure — documentation pass only

Refined the remaining five SQLite records using their specific official manual sections. All ten SQLite records and all four Git LFS records now have mechanism-specific sources, limits and concrete proposed checks. Kept SQLite effective journal mode, durability, contention, attachment scope and structural versus relationship checks separate; none substitutes for another. All 14 remain unverified because the target documentation checks have not been executed. These are live sources, and this bounded documentation review does not close the library-wide research or semantic review.

- [document-the-effective-database-journal-mode](techniques/document-the-effective-database-journal-mode.md)
- [document-transaction-durability-configuration](techniques/document-transaction-durability-configuration.md)
- [explain-database-lock-diagnostic-meaning](techniques/explain-database-lock-diagnostic-meaning.md)
- [name-supported-database-attachment-scope](techniques/name-supported-database-attachment-scope.md)
- [separate-integrity-and-relationship-validation](techniques/separate-integrity-and-relationship-validation.md)

### v0.1.11 PostgreSQL documentation reconciliation

All ten existing PostgreSQL techniques were re-read and refined against the official PostgreSQL 18 edition (backup methods, pg_dump, pg_restore, pg_dumpall, continuous archiving and SQL dump documentation). Replaced broad primary leads with specific edition references; retained earlier source notes and refined all ten checks and limits. Edition 18 is intentionally retained for continuity, not asserted to be the latest version. Distinct reader outcomes: archive format, recovery method, replication versus history, ownership and ACLs, global objects, PITR inputs, selective dependency coverage, snapshot scope, restore destination identity and tool compatibility. This is a documentation pass, not a database execution or library-wide semantic clearance; evidence remains unverified.

- [describe-selected-backup-archive-format](techniques/describe-selected-backup-archive-format.md)
- [distinguish-logical-dump-from-physical-backup](techniques/distinguish-logical-dump-from-physical-backup.md)
- [distinguish-replication-from-independent-backup](techniques/distinguish-replication-from-independent-backup.md)
- [document-backup-restoration-role-requirements](techniques/document-backup-restoration-role-requirements.md)
- [document-database-level-versus-cluster-level-backup-scope](techniques/document-database-level-versus-cluster-level-backup-scope.md)
- [document-point-in-time-recovery-inputs](techniques/document-point-in-time-recovery-inputs.md)
- [document-selective-restore-boundaries](techniques/document-selective-restore-boundaries.md)
- [explain-backup-consistency-scope](techniques/explain-backup-consistency-scope.md)
- [explain-restore-destination-version-isolation](techniques/explain-restore-destination-version-isolation.md)
- [identify-backup-tool-version-compatibility](techniques/identify-backup-tool-version-compatibility.md)

### v0.1.11 consolidated packaging, CI and browser research pass

Fifty existing techniques across five primary-tag families received claim-specific official references, distinct limitations and concrete proposed reader checks. Sources: Python Packaging User Guide and Python standard library documentation; Cargo Book; Go module, toolchain and command references; GitHub Actions workflow syntax; Playwright documentation. Sources are live references, not immutable pins. Checks are proposed fixture procedures, not executed target results. No evidence promotions, record identities, metadata, ordered steps or generated indexes were changed.

#### python-packaging (10 records)

- [Distinguish build backend from package runtime](techniques/distinguish-build-backend-from-package-runtime.md)
- [Distinguish distribution name from namespace package structure](techniques/distinguish-distribution-name-from-namespace-package-structure.md)
- [Distinguish optional extras from mandatory dependencies](techniques/distinguish-optional-extras-from-mandatory-dependencies.md)
- [Document dynamic package metadata origin](techniques/document-dynamic-package-metadata-origin.md)
- [Document metadata interpreter constraints](techniques/document-metadata-interpreter-constraints.md)
- [Document package metadata project URLs](techniques/document-package-metadata-project-urls.md)
- [Document Python environment markers](techniques/document-python-environment-markers.md)
- [Document source distribution versus wheel contents](techniques/document-source-distribution-versus-wheel-contents.md)
- [Explain package data inclusion](techniques/explain-package-data-inclusion.md)
- [Identify package command entry points](techniques/identify-package-command-entry-points.md)

#### rust-packaging (10 records)

- [Describe incompatible feature selections](techniques/describe-incompatible-feature-selections.md)
- [Document Cargo additive feature composition](techniques/document-cargo-additive-feature-composition.md)
- [Document feature-dependent public API surface](techniques/document-feature-dependent-public-api-surface.md)
- [Document feature implication relationships](techniques/document-feature-implication-relationships.md)
- [Document feature test matrix boundaries](techniques/document-feature-test-matrix-boundaries.md)
- [Explain Cargo default-feature behavior](techniques/explain-cargo-default-feature-behavior.md)
- [Explain dependency feature forwarding](techniques/explain-dependency-feature-forwarding.md)
- [Explain how downstream defaults are suppressed](techniques/explain-how-downstream-defaults-are-suppressed.md)
- [Name the feature configuration used for examples](techniques/name-the-feature-configuration-used-for-examples.md)
- [Separate feature availability from runtime activation](techniques/separate-feature-availability-from-runtime-activation.md)

#### go-modules (10 records)

- [Distinguish module cache from vendored sources](techniques/distinguish-module-cache-from-vendored-sources.md)
- [Document major-version import paths](techniques/document-major-version-import-paths.md)
- [Document module exclusion behavior](techniques/document-module-exclusion-behavior.md)
- [Document module graph selection semantics](techniques/document-module-graph-selection-semantics.md)
- [Document platform-specific build constraints](techniques/document-platform-specific-build-constraints.md)
- [Document workspace membership boundaries](techniques/document-workspace-membership-boundaries.md)
- [Explain module replacement scope](techniques/explain-module-replacement-scope.md)
- [Explain private module retrieval configuration](techniques/explain-private-module-retrieval-configuration.md)
- [Explain toolchain and language-version declarations](techniques/explain-toolchain-and-language-version-declarations.md)
- [Explain vendor-mode dependency selection](techniques/explain-vendor-mode-dependency-selection.md)

#### workflow-ci (10 records)

- [Distinguish workflow job output from an artifact](techniques/distinguish-workflow-job-output-from-an-artifact.md)
- [Document allowed-failure matrix entries](techniques/document-allowed-failure-matrix-entries.md)
- [Document reusable workflow input contracts](techniques/document-reusable-workflow-input-contracts.md)
- [Document timeout applicability](techniques/document-timeout-applicability.md)
- [Document workflow job dependency order](techniques/document-workflow-job-dependency-order.md)
- [Document workflow trigger event coverage](techniques/document-workflow-trigger-event-coverage.md)
- [Explain matrix fail-fast cancellation](techniques/explain-matrix-fail-fast-cancellation.md)
- [Explain skipped workflow job conditions](techniques/explain-skipped-workflow-job-conditions.md)
- [Explain workflow path filter applicability](techniques/explain-workflow-path-filter-applicability.md)
- [Name the actual execution shell in CI](techniques/name-the-actual-execution-shell-in-ci.md)

#### browser-testing (10 records)

- [Distinguish browser setup project and reader journey](techniques/distinguish-browser-setup-project-and-reader-journey.md)
- [Distinguish retried success from first-attempt success](techniques/distinguish-retried-success-from-first-attempt-success.md)
- [Document authenticated browser state reuse](techniques/document-authenticated-browser-state-reuse.md)
- [Document browser context isolation](techniques/document-browser-context-isolation.md)
- [Document browser test artifact privacy](techniques/document-browser-test-artifact-privacy.md)
- [Document browser test project identity](techniques/document-browser-test-project-identity.md)
- [Document browser trace capture conditions](techniques/document-browser-trace-capture-conditions.md)
- [Document device emulation scope](techniques/document-device-emulation-scope.md)
- [Explain browser test base URL selection](techniques/explain-browser-test-base-url-selection.md)
- [Separate browser engine and branded browser channel](techniques/separate-browser-engine-and-branded-browser-channel.md)

### Whole-catalog metadata screen

Recomputed against the candidate's unchanged catalog index. Exact normalized comparison is lexical (case folding, punctuation and accents simplified), not semantic equivalence proof. Primary tag is only a grouping heuristic, not a canonical taxonomy. Direct ordered references do not include optional research-guide links; absence of a direct reference is not a defect by itself.

| Measurement | Count |
| --- | ---: |
| active technique metadata rows | 997 |
| primary tag families | 196 |
| exact normalized title collision groups | 0 |
| exact normalized summary collision groups | 0 |
| exact normalized use when collision groups | 0 |
| missing use when | 0 |
| missing tags | 0 |
| ordered active techniques | 177 |
| unreferenced active techniques | 820 |
| primary tag families without direct ordered reference | 157 |
| primary tag families without observed or verified record | 174 |

Remaining research work: inspect unresolved individual source claims, review semantically related records beyond exact matching, and preserve honest evidence classifications. The standalone reuse grant remains owner-controlled. No new gate or runtime subsystem.

### v0.1.11 full technique-body reconciliation

A temporary non-gating read-only diagnostic on the public Ubuntu runner inspected all 997 active technique bodies using the 1,138-record index. The first run identified 133 missing explicit Problem sections and 129 missing Limits sections. The 133 affected existing records received individual problem and limitation guidance while preserving all metadata, examples, existing result checks and evidence classifications. The four records with an existing Limits section retained it. No new records or runtime features.

| Section | Missing before | Missing after |
| --- | ---: | ---: |
| check | 0 | 0 |
| evidence | 0 | 0 |
| example | 0 | 0 |
| limits | 129 | 0 |
| practice | 0 | 0 |
| problem | 133 | 0 |

- [Initial diagnostic run](https://github.com/vixttha/README-HQ/actions/runs/48232589437), tested merge preview `96f75adff156452aca60f915cf063f2ec29ad02e`.
- [Post-repair diagnostic run](https://github.com/vixttha/README-HQ/actions/runs/48233386835), tested merge preview `e36171feaced683e647b4a91e0187fdf82f014e2`, development head `fb4b40e8e63d03380292dc39d729aedd08d1d6af`.
- [Exact legacy repair diff](https://github.com/vixttha/README-HQ/compare/9f9874b6bca6c1196a5f5edd21be0410013536d5...fb4b40e8e63d03380292dc39d729aedd08d1d6af).

The second audit detected no missing sections or broken relative-path candidates under its limited parser, and every elevated-evidence technique has at least one external Markdown link. It counted 488 distinct external Markdown URLs, 581 active records using the broad-primary-lead/no-separate-source-note heuristic, 56 active records without an external Markdown link, 151 groups of repeated normalized evidence text and 147 groups of repeated normalized limitations. These are triage signals, not proof that individual references are invalid, that records are duplicates, or that an original illustrative technique requires an external source. External link availability, fragments, exact source support and target execution were not checked by the diagnostic. No evidence promotions or licensing changes. The temporary workflow step was removed, restoring the preceding workflow exactly.

### v0.1.11 combined knowledge and release finalization

Continue the frozen inventory on PR #172 from the qualified head `33530879772db9bda6297054a8509dee45ceaedd`. Completion requires claim-specific source review, substantive semantic reconciliation, correction of misleading or generic guidance, an explicit library licensing decision, canonical publication protection, actual CodeRabbit review, exact cross-platform qualification, and an owner-authorized integration with post-merge readback. Do not substitute structural tests for knowledge verification or mark unfinished work deferred without owner direction.

#### Security guidance follow-up

Reviewed the ten session-security and ten security-logging records against the pinned [OWASP cheat sheets](https://github.com/OWASP/CheatSheetSeries/tree/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets) and, for file rotation, the [Python 3.12 handler documentation](https://docs.python.org/3.12/library/logging.handlers.html#rotatingfilehandler). Nineteen records now refer to commit-specific sources and one to edition-specific guidance. Rewrote twenty reader checks and limits for isolated synthetic fixtures. All metadata and evidence levels remain unchanged; source inspection is not a target execution or a security assurance. Retain distinctions among credential recovery, session renewal, revocation, logout, role changes, concurrent sessions, authentication and authorization; and among event time, receipt time, actor, outcome, schema, access, retention, rotation, sink failure and log purpose.

#### Publication and licensing reconciliation

The former canonical-push job had write permission and could create a generated commit after integration. The reviewed change now includes its indexes and the existing validation workflow checks them on both event types without repository write permission. Canonical branch settings are a separate control: the observed branch reports protection disabled, detailed protection returned 403 and the ruleset endpoint was unavailable. Recommended settings are the exact library branch only, pull-request integration, the existing Ubuntu and Windows status checks, and no force push or deletion; no extra reviewer requirement is proposed for the solo workflow. These settings have not been activated or verified by this change.

The main README HQ scoped PolyForm Strict grant covers designated distribution material and excludes independent tools. A separate prospective library-specific scope is needed for owner-held catalog expression, original tooling and derived indexes; third-party materials, citations, trademarks and prior grants must remain outside any new grant. PolyForm Strict alone does not authorize copying, adapting or redistributing the library as software. A separate, precisely bounded permission would be required if those uses are intended. No license text or operative grant is added before the owner selects the exact library reuse model and confirms rights.

A full read-only CodeRabbit review was requested at [PR #172](https://github.com/vixttha/README-HQ/pull/172#issuecomment-7545647982); completion and findings must be read back. This request is not itself a review result. Remaining library-wide source and semantic obligations are not waived.

#### Metrics and telemetry follow-up

All ten metrics and ten telemetry records received claim-specific pinned references and individual proposed checks and limitations. Sources inspected: [Prometheus documentation](https://github.com/prometheus/docs/tree/05422021747fe0809176829dd730cf35f01893fe/docs), [Prometheus query and alert documentation](https://github.com/prometheus/prometheus/tree/646552db48a98789cc54f85709b3fa9aebbf1631/docs), [OpenTelemetry documentation](https://github.com/open-telemetry/opentelemetry.io/tree/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs), and [OTLP exporter specification](https://github.com/open-telemetry/opentelemetry-specification/blob/d3b3d66813f3aa0ca7206eb5a58e366cabfbe492/specification/protocol/exporter.md). Retain distinct purposes for missing data, alert interpretation, counter/gauge semantics, batch freshness, histograms, endpoint access, resets, cardinality, aggregation windows, denominator, instrumentation, export, signal purposes, correlation, failure, resource identity, transport, sampling, propagation, span links and redaction. No new identities or evidence promotions; proposed checks are not target execution.

#### Standalone scope inventory and review-provider result

At reference candidate `71cd247144ea304ec0884f3424129864f26d56c9` the tree contains 1,138 record files, 25 generated catalog files, 22 version records/guides, one source-inspection example guide, two Python tool/test files, one workflow and four root guidance files. This groups the actual paths for a proposed separate licensing scope; it does not establish ownership of third-party expression, prior grants, or the final terms. The main product's scoped license does not cover this independent library automatically. No license is applied.

CodeRabbit returned: "Review skipped: 1125 files exceed the limit of 100." The requested full review did not run. A legitimate bounded review decomposition must cover the changed files within the provider's actual limit without merging unqualified portions of the canonical branch or treating a skipped review as successful. No paid review or auto-fix was authorized or enabled. Source and semantic closure remain incomplete.

#### Cross-family semantic follow-up

Screened all 997 active metadata records using IDF-weighted binary token cosine over title, summary and applicability, comparing different primary tags. At threshold 0.22 the heuristic returned 231 candidate pairs. Examined the top 28 metadata pairs and 17 actual record bodies for the selected strongest overlaps. Nine records were clarified with explicit general/specialist boundaries; the already documented systemd readiness distinction was retained. Two generic problem statements corrected. Improved source/check guidance for KiCad fabrication outputs, .NET runtime identifiers, static notebook rendering, saved widget state and fresh kernel execution. No additional certain duplicate established in the reviewed subset; this does not clear the remaining candidates or prove exhaustive semantic distinctness. No lifecycle, metadata, ordered reference or index changes.

Post-review source correction: the edition-specific nbconvert hosted URL could not be retrieved, so both notebook records now cite the [actual v7.17.2 source at its resolved commit](https://github.com/jupyter/nbconvert/blob/e681152f214b65387f875aad96a4726994533a0b/docs/source/execute_api.rst). The retrieved source includes execution and stored widget-state sections. No evidence promotion.

#### Test design, documentation publication, writing, accessibility and internationalization follow-up

Fifty existing unverified records received individual Problem, Limits, Result to check and Evidence rewrites without changing metadata. Sources: [pytest documentation at a pinned commit](https://github.com/pytest-dev/pytest/tree/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en), [GitHub Pages documentation at a pinned commit](https://github.com/github/docs/tree/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages), [Google procedural style guide](https://developers.google.com/style/procedures), [UI guidance](https://developers.google.com/style/ui-elements), [accessible documentation](https://developers.google.com/style/accessibility), [prescriptive guidance](https://developers.google.com/style/prescriptive-documentation), [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/), [internationalization terminology](https://www.w3.org/TR/2026/DNOTE-ltli-20261120/), [dated internationalization glossary](https://www.w3.org/TR/2024/DNOTE-i18n-glossary-20240118/), [localized manifest guidance](https://www.w3.org/TR/2026/NOTE-localizable-manifests-20261120/), [Intl examples](https://www.w3.org/International/articles/intl/index.en.html), [language and direction metadata](https://www.w3.org/TR/string-meta/), [specification guidance](https://www.w3.org/TR/international-specs/), and [CLDR MessageFormat edition 49](https://www.unicode.org/reports/tr35/49/tr35-messageFormat.html). Twenty records use commit-pinned sources, eleven dated or edition-specific references, and nineteen live references. Sources supporting general context are identified as such rather than as proof of the target implementation. Distinguish collection from execution, fixture setup from assertion outcomes, source from deployment, preview from publication, instructions from outcome checks, accessibility examples from conformance, and language from locale, direction, time zone and serialized values. The existing observed image-alternatives record is unchanged. No evidence promotions, new identities or completed target checks; catalog-wide source and semantic obligations remain open.

#### Continued cross-family reconciliation

Resumed the previous 231-pair metadata screen rather than restarting it; examined ranks 29–95 (67 additional metadata pairs) and 15 corresponding actual technique bodies. Clarified 13 records: build target versus OTA compatibility; restore identity versus recovery exercise; version retirement versus redirects; package extras versus optional feature adoption; dynamic matrices versus ordinary producer/consumer handoff; symptom-specific recovery versus task-local help; Python interpreter selection versus Conda environment identity; fabrication/assembly outputs versus parts lists; nonblocking status versus focus transition; model-card license metadata versus actual applicable terms; duplicate heading anchors versus source/site rendering. Reciprocal distinctions are linked where useful. Existing SemVer deprecation-policy relationship retained. Seven records received specific source/check improvements, including correcting the Conda activation reference from export documentation to environment management and replacing the broad model card limitation. Sources inspected include [Docusaurus versioning](https://docusaurus.io/docs/versioning/), [pinned GitHub Actions matrix guidance](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations.md), [Conda environment management](https://docs.conda.io/projects/conda/en/24.7.x/user-guide/tasks/manage-environments.html), [KiCad 9.0 PCB editor](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html), [WCAG 2.2 status messages](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#status-messages), [Hugging Face model cards](https://huggingface.co/docs/hub/main/en/model-cards) and [pinned GitHub section link guidance](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md#section-links). No additional definite duplicate established in the examined subset; 136 candidates in the earlier heuristic screen remain. No evidence promotions or target execution claims. All identities, lifecycle states and indexes unchanged.

#### Completion of the ranked cross-family candidate screen

Reviewed the remaining 136 metadata pairs (ranks 96–231) in the existing heuristic screen, for 231 of 231 total candidates examined across the three passes. Inspected 16 corresponding record bodies in the final ranked segment and refined 11 records: first-result recognition versus next action, current procedural state versus prerequisites, new section navigation versus preserved inbound links, host archive status versus reader handoff, distinct Kubernetes probe effects versus a general readiness check, docs.rs build failure versus site publication failure, private advisory handling versus general reporting, host feature availability versus support routing, broker confirmation versus webhook acknowledgment, and versioned docs snapshots versus unreleased changelog entries. Six records received source/check improvements. Source references include the [pinned GitHub formatting guide](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md), [Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/), [Docs.rs builds](https://docs.rs/about/builds), [GitHub advisory concepts](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories), [repository feature settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository) and [Docusaurus versioning](https://docusaurus.io/docs/versioning/). No additional definite duplicate established in the reviewed body subset. Completion of this ranked metadata screen does not establish full body-by-body semantic uniqueness or source-claim correctness; no remaining obligation is waived. All catalog metadata and evidence levels remain unchanged.


#### Standalone library license — owner-approved continuation

On 2026-12-09 the owner approved PolyForm Strict 1.0.0 for the independent Technique Library with permission for humans and agents to learn and apply practices in independently authored READMEs without permission to redistribute the library. See [LICENSE](LICENSE) and the [scope and separate permission](README.md#license-and-independent-readme-use). Earlier statements about unresolved licensing above describe their historical checkpoints. No third-party rights or previous valid grants are superseded; no technique identities, evidence levels, generated indexes or workflow changes are made by this licensing change. Full source and semantic review remain open.

#### Dataset-processing reconciliation (2026-12-09)

Reviewed all ten dataset-processing records against [pinned Datasets documentation](https://github.com/huggingface/datasets/tree/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source). Replaced broad streaming references with specific cache, batch cardinality, decoding, ordering, resume, fingerprint, shuffle, cache bypass and selection references; rewrote ten limits and ten proposed reader checks, and distinguished the related mechanisms. No evidence promotion, inventory, index or workflow change. Full source and semantic review remain incomplete.

#### Development-container and SPDX family reconciliation (2026-12-09)

Reviewed the bodies of eight devcontainer-lifecycle and four spdx-expressions techniques against inspected pinned source documentation. Refined all 12 limitations and proposed reader checks, distinguishing related mechanisms in the records. Source revisions: [Dev Containers](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md), [SPDX grammar](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). No target execution or evidence promotion, no additional confirmed duplicate within these families, no inventory, index or workflow change. This is a bounded review, not exhaustive semantic or source clearance.

#### CLI search reconciliation (2026-12-09)

Reviewed all ten CLI search records against the [pinned ripgrep guide](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md) and [exit-status manual source](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/crates/core/flags/doc/template.rg.1#L126-L142). Replaced generic problems, limits and proposed reader checks with specific examples addressing outcome codes, case policy, encoding, binary detection, literal syntax, multiline boundaries, preprocessing, ignore precedence, file types and hidden paths. The related records cover distinct mechanisms; no additional definite duplicate identified in this family. Evidence classifications and record metadata unchanged; proposed fixture checks have not been executed in a target project. The broader source and semantic reconciliation remains incomplete.

#### Markdown authoring reconciliation (2026-12-09)

Inspected all eight Markdown authoring records and the [pinned GitHub writing documentation](https://github.com/github/docs/tree/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github). Refined six records covering link fallback, escaped table delimiters, literal fences, static checklist authority, intentional line breaks and footnotes. Retained the two previously reconciled anchor records with distinct collision and maintenance purposes. No evidence promotion or catalog metadata change; proposed checks and cross-host rendering remain unexecuted.

#### v0.1.11 bounded release conclusion (owner-selected Option C)

The owner ended exhaustive pre-release research and selected a bounded material-defect audit. At checkpoint `03e78e84ec302ce20c55f653d465b5b6ec4be1ce`, all 1,138 catalog records matched unique indexed paths in the complete Git tree; no missing or unindexed knowledge paths, invalid active references, duplicate normalized active technique titles or summaries, or missing required active metadata were found. Existing full-body section diagnostics and ranked semantic screening remain historical evidence, not proof of exhaustive knowledge accuracy. Both public runners passed the existing 17 regressions at the checkpoint ([run 48278528823](https://github.com/vixttha/README-HQ/actions/runs/48278528823)). Preserve 997 active and three retired techniques, 107 combinations and 31 presets. Evidence remains 3 verified, 33 observed and 964 unverified technique records. Future knowledge refinements are maintenance, not a release gate. PolyForm Strict terms are implemented. CodeRabbit is optional and its skipped review is not a pass; canonical branch protection remains disabled and administration access is unavailable. The workflow is read-only. Release means qualified integration into the canonical library branch through PR #172, not main or a separate package. Earlier candidate statements above describe their historical checkpoints.
