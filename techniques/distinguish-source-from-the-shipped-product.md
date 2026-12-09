<!-- catalog
{
  "title": "Distinguish source from the shipped product",
  "summary": "Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "project-scope"
  ],
  "aliases": [
    "source distribution distinction"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The source tree and the distributed product have different names, terms, or components."
}
-->

# Distinguish source from the shipped product

**Use when.** The source tree and the distributed product have different names, terms, or components.

**Reader task.** Purpose and audience.

**Problem.** A repository checkout and the product distributed from it can have different components, names or terms, confusing adoption and licensing.

**Practice.** Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. VS Code does this for Code - OSS and Microsoft’s Visual Studio Code distribution.

**Example (illustrative).** This repository builds the open-source editor. The company-branded installer is distributed separately with its own terms.

**Limits.** Identify the precise distribution and applicable terms without extending rights to unrelated files. A source listing does not prove that a release exists or is installable.

**Result to check.** A reader can correctly identify which download and license apply.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [VS Code source and distribution](https://github.com/microsoft/vscode/blob/f26893c248aa2b2ef1f3dba2134d9d1806559186/README.md#L9-L15)
