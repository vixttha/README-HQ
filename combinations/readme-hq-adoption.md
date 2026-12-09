<!-- catalog
{
  "title": "Adopt without disturbing the host project",
  "summary": "Find the official package and terms, verify the bytes and preserve existing target history; do not install while publication is pending.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "readme-hq",
    "documentation-design"
  ],
  "aliases": [
    "readme-hq-adoption design"
  ],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "distinguish-source-from-the-shipped-product",
    "installation-methods",
    "copy-in-or-template-adoption-path",
    "describe-what-the-installer-changes",
    "artifact-verification-instructions",
    "preview-changes-before-applying-them",
    "safe-configuration-example",
    "upgrade-or-migration-route",
    "save-or-persistence-checkpoint",
    "clean-consumer-adoption-test",
    "license-and-reuse-link"
  ]
}
-->

# Adopt without disturbing the host project

**Reader task.** Find the official package and terms, verify the bytes and preserve existing target history; do not install while publication is pending.

**Use when.** A repository-native toolkit needs this reader journey; select only applicable steps.

| Step | Technique | Contribution |
| --- | --- | --- |
| 1 | [Distinguish source from the shipped product](../techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. |
| 2 | [Installation methods](../techniques/installation-methods.md) | Distinguish packages, installers, source builds, and other supported options. |
| 3 | [Copy-in or template adoption path](../techniques/copy-in-or-template-adoption-path.md) | Identify what to copy, where it goes, and how to check the resulting project. |
| 4 | [Describe what the installer changes](../techniques/describe-what-the-installer-changes.md) | Tell readers where binaries or files are installed, which persistent user settings change, and what supported option controls those changes. |
| 5 | [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| 6 | [Preview changes before applying them](../techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. |
| 7 | [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| 8 | [Upgrade or migration route](../techniques/upgrade-or-migration-route.md) | Name the starting version, intended destination, and relevant migration guide. |
| 9 | [Save or persistence checkpoint](../techniques/save-or-persistence-checkpoint.md) | Tell readers what should survive a restart and how to confirm it. |
| 10 | [Clean consumer adoption test](../techniques/clean-consumer-adoption-test.md) | Verify documented copy-in or install steps in a fresh consumer project. |
| 11 | [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |

**Result to check.** Find the official package and terms, verify the bytes and preserve existing target history; do not install while publication is pending.

**Evidence.** Design based on pinned catalog 88feb6971d2f49c530535f09d0defb1e9e1808bf. The README HQ v0.0.7.1 documentation checkpoint is the intended first adaptation. No new reader-journey test is claimed yet.

**Limits.** This is a proposed reusable combination, not an authorization to publish, install, or enable additional tools. Omit irrelevant techniques. Evidence of individual techniques does not establish effectiveness of the combined route.
