<!-- catalog
{
  "title": "Unified reader journey for a branch-native toolkit",
  "summary": "Orient, demonstrate, adopt, verify and maintain a toolkit through five complementary reader journeys.",
  "tasks": [
    "overview",
    "quickstart",
    "first-result",
    "navigation",
    "verification",
    "handoff"
  ],
  "tags": [
    "readme-hq",
    "documentation-design"
  ],
  "aliases": [
    "readme-hq unified master combination"
  ],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "project-purpose-statement",
    "value-proposition",
    "audience-and-use-cases",
    "project-status-and-maturity",
    "capabilities-at-a-glance",
    "scope-boundaries",
    "one-prominent-first-action",
    "role-based-entry-points",
    "table-of-contents-or-jump-links",
    "clear-heading-hierarchy",
    "descriptive-link-labels",
    "prerequisites-next-to-the-task",
    "prerequisite-or-installation-check",
    "starting-directory-and-checkout",
    "copyable-quickstart",
    "offer-an-isolated-trial-command",
    "minimal-working-example",
    "sample-fixture-or-starter-input",
    "first-success-milestone",
    "expected-output-contract",
    "first-successful-result-link",
    "next-action-after-success",
    "cleanup-or-reset-instructions",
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
    "license-and-reuse-link",
    "claim-scope-labels",
    "declared-versus-observed-evidence",
    "exact-revision-walkthrough",
    "map-each-claim-to-the-check-that-can-reproduce-it",
    "combined-commit-proof",
    "permanent-proof-links",
    "snapshot-source-identity",
    "lightweight-link-verification",
    "human-guide-for-a-structured-inventory",
    "document-the-scripting-interface",
    "offer-a-smoke-test-and-a-full-reproduction-separately",
    "agent-instruction-pointer",
    "architecture-or-flow-diagram",
    "text-equivalent-for-a-chart-or-diagram",
    "independent-version-lines",
    "changelog-and-version-navigation",
    "draft-archive-and-publication-stages",
    "relative-navigation",
    "section-deep-links",
    "progressive-disclosure",
    "support-and-issue-route",
    "separate-diagnostic-capture-from-sharing",
    "explain-where-project-decisions-are-made"
  ]
}
-->

# Unified reader journey for a branch-native toolkit

**Reader task.** Understand the product, try it, adopt it independently, verify its claims and find the development workspaces.

**Use when.** A repository-native toolkit serves both humans and coding agents and has documented examples, distribution boundaries and persistent branch workspaces.

This master combination unites the five existing proposals without changing their order or dropping any of their 57 distinct techniques. Present one cohesive homepage, not five competing introductions. Use shared navigation and place supporting detail near the task it serves. Keep the individual combinations available for selective reuse.

## 1. Orient humans and agents without friction

Identify the product, its limits and the right first route without installing anything. [Individual combination](readme-hq-orientation.md).

| Technique | Contribution |
| --- | --- |
| [State the project’s purpose](../techniques/project-purpose-statement.md) | Tell a new reader what the project does and what they can accomplish with it. |
| [Value proposition](../techniques/value-proposition.md) | Explain the practical payoff or problem the project removes. |
| [Audience and use cases](../techniques/audience-and-use-cases.md) | Name the people and jobs the project serves. |
| [Project status and maturity](../techniques/project-status-and-maturity.md) | Distinguish a preview, stable release, or archived project. |
| [Capabilities at a glance](../techniques/capabilities-at-a-glance.md) | Show the few important things readers can do today. |
| [Scope boundaries](../techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. |
| [One prominent first action](../techniques/one-prominent-first-action.md) | Lead with a recognizable task such as play, try, install, or adopt. |
| [Route by reader task](../techniques/role-based-entry-points.md) | Give distinct reader goals clear routes from the same homepage. |
| [Table of contents or jump links](../techniques/table-of-contents-or-jump-links.md) | Expose major sections when the page is long enough to need them. |
| [Clear heading hierarchy](../techniques/clear-heading-hierarchy.md) | Organize sections in a predictable structure for visual scanning and assistive navigation. |
| [Descriptive link labels](../techniques/descriptive-link-labels.md) | Use text that tells the reader where the link goes or what it does. |

## 2. Reach a reproducible first result

Run the disposable demo at a reviewed revision and inspect the expected passed, failed and unchecked receipts. [Individual combination](readme-hq-first-result.md).

| Technique | Contribution |
| --- | --- |
| [Prerequisites next to the task](../techniques/prerequisites-next-to-the-task.md) | Name tools, versions, access, and prior setup before any commands depend on them. |
| [Prerequisite or installation check](../techniques/prerequisite-or-installation-check.md) | Show a fast way to check that the local environment is ready before the demo. |
| [Starting directory and checkout](../techniques/starting-directory-and-checkout.md) | State where commands begin and which revision or project root they expect. |
| [Write a copyable Quickstart](../techniques/copyable-quickstart.md) | Give readers ordered commands they can paste into the supported shell. |
| [Offer an isolated trial command](../techniques/offer-an-isolated-trial-command.md) | Give the reader a short way to try a tool without installing it into their project. |
| [Minimal working example](../techniques/minimal-working-example.md) | Show the smallest realistic input and operation that demonstrate the capability. |
| [Sample fixture or starter input](../techniques/sample-fixture-or-starter-input.md) | Provide a small known input that readers can use immediately. |
| [Show a recognizable first result](../techniques/first-success-milestone.md) | Tell the reader what success looks like immediately after the first real task. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [First successful result link](../techniques/first-successful-result-link.md) | Point to the file, page, or artifact the task created so it is easy to inspect. |
| [Next action after success](../techniques/next-action-after-success.md) | Offer a natural second task once the first one works. |
| [Cleanup or reset instructions](../techniques/cleanup-or-reset-instructions.md) | Show how a reader can leave a temporary demo or restore a clean starting point. |

## 3. Adopt without disturbing the host project

Find the official package and terms, verify the bytes and preserve existing target history; do not install while publication is pending. [Individual combination](readme-hq-adoption.md).

| Technique | Contribution |
| --- | --- |
| [Distinguish source from the shipped product](../techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. |
| [Installation methods](../techniques/installation-methods.md) | Distinguish packages, installers, source builds, and other supported options. |
| [Copy-in or template adoption path](../techniques/copy-in-or-template-adoption-path.md) | Identify what to copy, where it goes, and how to check the resulting project. |
| [Describe what the installer changes](../techniques/describe-what-the-installer-changes.md) | Tell readers where binaries or files are installed, which persistent user settings change, and what supported option controls those changes. |
| [Artifact verification instructions](../techniques/artifact-verification-instructions.md) | Explain how to compare a downloaded artifact with its recorded digest. |
| [Preview changes before applying them](../techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Upgrade or migration route](../techniques/upgrade-or-migration-route.md) | Name the starting version, intended destination, and relevant migration guide. |
| [Save or persistence checkpoint](../techniques/save-or-persistence-checkpoint.md) | Tell readers what should survive a restart and how to confirm it. |
| [Clean consumer adoption test](../techniques/clean-consumer-adoption-test.md) | Verify documented copy-in or install steps in a fresh consumer project. |
| [License and reuse link](../techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. |

## 4. Make every important claim traceable

Follow a capability claim to an exact run or receipt, distinguishing historical evidence from new work. [Individual combination](readme-hq-evidence.md).

| Technique | Contribution |
| --- | --- |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |
| [Distinguish intended checks from results](../techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. |
| [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| [Map each claim to the check that can reproduce it](../techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) | Pair the claim or reported result with its command, expected outcome, and the data it produces. |
| [Combined-commit proof](../techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. |
| [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Lightweight link verification](../techniques/lightweight-link-verification.md) | Check that critical relative targets and anchors resolve at the claimed revision. |
| [Human guide for a structured inventory](../techniques/human-guide-for-a-structured-inventory.md) | Pair a machine-readable manifest with an explanation of its reader-facing purpose. |
| [Document the scripting interface](../techniques/document-the-scripting-interface.md) | Show where scripts can find structured output and which outcomes return which exit codes. |
| [Offer a smoke test and a full reproduction separately](../techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. |

## 5. Navigate an independent branch ecosystem

Find the right branch, version, instructions and help without inferring permissions or mandatory dependencies. [Individual combination](readme-hq-continuity.md).

| Technique | Contribution |
| --- | --- |
| [Link authoritative agent instructions](../techniques/agent-instruction-pointer.md) | Point an agent to the repository’s applicable instructions from the README. |
| [Architecture or flow diagram](../techniques/architecture-or-flow-diagram.md) | Show component relationships or the order of steps. |
| [Text equivalent for a chart or diagram](../techniques/text-equivalent-for-a-chart-or-diagram.md) | Put essential values, conclusions, or relationships in surrounding text. |
| [Independent version lines](../techniques/independent-version-lines.md) | Name the product, README, or collection beside each version when their release lines differ. |
| [Changelog and version navigation](../techniques/changelog-and-version-navigation.md) | Show where release history lives and which version the reader is viewing. |
| [Draft, archive, and publication stages](../techniques/draft-archive-and-publication-stages.md) | Keep proposed text, frozen snapshots, and the published default-branch README distinguishable. |
| [Relative navigation](../techniques/relative-navigation.md) | Link same-checkout guides and assets with paths relative to the Markdown file. |
| [Section deep links](../techniques/section-deep-links.md) | Send the reader to the relevant part of a guide and recheck anchors when headings change. |
| [Progressive disclosure](../techniques/progressive-disclosure.md) | Collapse optional details or move them to a clearly labeled supporting document. |
| [Support and issue route](../techniques/support-and-issue-route.md) | Tell readers where to report a bug or ask for help and what evidence to include. |
| [Separate diagnostic capture from sharing](../techniques/separate-diagnostic-capture-from-sharing.md) | Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. |
| [Explain where project decisions are made](../techniques/explain-where-project-decisions-are-made.md) | Link a project’s governance and identify who makes major decisions. |

## Integration of the five journeys

Place the purpose and primary action first. Give other reader goals a compact directory. Explain the workflow once; put the runnable example and expected result together, then the adoption and evidence paths. Provide a dedicated BNAI Branch Tools section with the actual project-local names, direct branch links and responsibilities, including lifecycle or verification limitations. Keep retired tools historical and optional tools independent; do not imply every installed workspace was executed. Use plain typography and functional diagrams only unless approved branding exists.

**Result to check.** From the homepage, a reader can choose the correct route, reproduce the documented demo, recognize the receipts, locate the official distribution and its terms, trace evidence to an exact revision, and find the right project-local branch. Judge each technique by its contribution, not its presence as decoration or by an arbitrary count.

**Evidence.** Pinned library 88feb6971d2f49c530535f09d0defb1e9e1808bf; five source proposals at 3564f0cb148ff09d94116078576a9e6a735f7930. The first adaptation is the v0.0.7.1 README HQ homepage draft. Existing product evidence applies only to its named revision. No combined reader-journey result or public adoption is claimed yet.

**Limits.** Not every technique is appropriate for every project. Do not inflate the README to force all 57 into visible text; some techniques describe supporting checks or linked guidance. This design is separate from the product package and canonical catalog until reviewed.
