<!-- catalog
{
  "title": "Independent Adoption System",
  "summary": "Explain version-matched installation, private setup, migration and recoverable state.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "mega-combination",
    "adoption"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "installation-methods",
    "published-release-link",
    "label-ownership-of-installation-channels",
    "artifact-verification-instructions",
    "distinguish-source-from-the-shipped-product",
    "license-and-reuse-link",
    "snapshot-source-identity",
    "copy-in-or-template-adoption-path",
    "describe-what-the-installer-changes",
    "show-the-permissions-automation-needs",
    "safe-configuration-example",
    "scope-boundaries",
    "use-labeled-callouts-at-the-point-of-action",
    "concise-comparison-table",
    "claim-scope-labels",
    "show-how-to-enable-optional-capabilities",
    "clean-consumer-adoption-test",
    "save-or-persistence-checkpoint",
    "upgrade-or-migration-route",
    "give-readers-an-upgrade-preflight",
    "state-which-saved-data-a-release-can-open",
    "send-readers-to-docs-for-their-installed-version",
    "preview-changes-before-applying-them",
    "show-a-restore-check-against-a-separate-destination",
    "document-what-happens-with-concurrent-writers",
    "document-automatic-retry-boundaries",
    "explain-what-happens-when-a-step-is-repeated",
    "recovery-beside-the-failed-step",
    "explain-what-uninstall-removes-and-retains",
    "map-application-files-by-purpose",
    "diagnostic-decision-guide"
  ]
}
-->

# Independent Adoption System

**Reader task.** Explain version-matched installation, private setup, migration and recoverable state.

**Use when.** Explain version-matched installation, private setup, migration and recoverable state. The target project has the relevant real capabilities or documentation needs.

**Component combinations (in order).**

- [Official Download Route](reader-official-download-route.md)
- [Package Identity and Rights](reader-package-identity-and-rights.md)
- [Installer Effects](reader-installer-effects.md)
- [Private Setup and Permissions](reader-private-setup-and-permissions.md)
- [Read-Only vs. Writable Hosts](reader-read-only-vs-writable-hosts.md)
- [Independent Branch Adoption](reader-independent-branch-adoption.md)
- [Versioned Upgrade Path](reader-versioned-upgrade-path.md)
- [Safe Migration Preview](reader-safe-migration-preview.md)
- [Concurrent Writing and Recovery](reader-concurrent-writing-and-recovery.md)
- [State Preservation and Removal](reader-state-preservation-and-removal.md)

| Technique | Contribution |
| --- | --- |
| [Installation methods](../techniques/installation-methods.md) | Distinguish packages, installers, source builds, and other supported options. |
| [Published release link](../techniques/published-release-link.md) | Give a direct path to the release named in the README and its release notes. |
| [Label ownership of installation channels](../techniques/label-ownership-of-installation-channels.md) | Identify who maintains and supports each package or installer so readers know where to report installation problems. |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Distinguish source from the shipped product](../techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. |
| [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Copy-in or template adoption path](../techniques/copy-in-or-template-adoption-path.md) | Identify what to copy, where it goes, and how to check the resulting project. |
| [Describe what the installer changes](../techniques/describe-what-the-installer-changes.md) | Tell readers where binaries or files are installed, which persistent user settings change, and what supported option controls those changes. |
| [Show the permissions automation needs](../techniques/show-the-permissions-automation-needs.md) | Name the caller permissions the example needs and what each one allows. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Scope boundaries](../techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. |
| [Use labeled callouts at the point of action](../techniques/use-labeled-callouts-at-the-point-of-action.md) | Use short labeled notices for important context or consequences beside the relevant step. |
| [Concise comparison table](../techniques/concise-comparison-table.md) | Present repeated choices in a table when readers need to compare the same attributes. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Show how to enable optional capabilities](../techniques/show-how-to-enable-optional-capabilities.md) | Identify what the base install enables and which feature flag or package extra enables each optional capability. |
| [Clean consumer adoption test](../techniques/clean-consumer-adoption-test.md) | Verify documented copy-in or install steps in a fresh consumer project. |
| [Save or persistence checkpoint](../techniques/save-or-persistence-checkpoint.md) | Tell readers what should survive a restart and how to confirm it. |
| [Upgrade or migration route](../techniques/upgrade-or-migration-route.md) | Name the starting version, intended destination, and relevant migration guide. |
| [Give readers an upgrade preflight](../techniques/give-readers-an-upgrade-preflight.md) | Link a compatibility check readers can run before an upgrade changes their existing installation. |
| [State which saved data a release can open](../techniques/state-which-saved-data-a-release-can-open.md) | Name which older saves, archives, or project files the new version can read, and describe rollback separately where supported. |
| [Send readers to docs for their installed version](../techniques/send-readers-to-docs-for-their-installed-version.md) | Label stable and development docs links so readers can match them to the version they are using. |
| [Preview changes before applying them](../techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. |
| [Show a restore check against a separate destination](../techniques/show-a-restore-check-against-a-separate-destination.md) | Pair a backup path with a small restore exercise into a separate destination and show what to inspect in the restored copy. |
| [Document what happens with concurrent writers](../techniques/document-what-happens-with-concurrent-writers.md) | Say which shared state is protected, when writers wait or fail, and whether the behavior depends on the storage backend or deployment mode. |
| [Document automatic retry boundaries](../techniques/document-automatic-retry-boundaries.md) | Tell automated readers which responses allow another attempt, which server signal controls the delay, and when retries should stop. |
| [Explain what happens when a step is repeated](../techniques/explain-what-happens-when-a-step-is-repeated.md) | State whether repeating a command converges on the same result, resumes work, or creates another copy. |
| [Recovery beside the failed step](../techniques/recovery-beside-the-failed-step.md) | Put a common failure and its recovery close to the command or action that produces it. |
| [Explain what uninstall removes and retains](../techniques/explain-what-uninstall-removes-and-retains.md) | State which commands or files uninstall removes and what happens to data, configuration, caches, or installed components. |
| [Map application files by purpose](../techniques/map-application-files-by-purpose.md) | List the locations for user data, configuration, runtime state, and cache on supported platforms. |
| [Diagnostic decision guide](../techniques/diagnostic-decision-guide.md) | Route different symptoms to the relevant fix instead of listing generic troubleshooting. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Explain version-matched installation, private setup, migration and recoverable state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Owner-supplied RepoTracelith mega design 3; union of ten linked small combinations with first occurrence retained. Composition proposal, not a verified reader outcome.
