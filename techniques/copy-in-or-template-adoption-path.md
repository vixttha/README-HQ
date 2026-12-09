<!-- catalog
{
  "title": "Copy-in or template adoption path",
  "summary": "Identify what to copy, where it goes, and how to check the resulting project.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "onboarding"
  ],
  "aliases": [
    "copy template into project"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Adopters need to copy a small set of files into an existing checkout."
}
-->

# Copy-in or template adoption path

**Use when.** Adopters need to copy a small set of files into an existing checkout.

**Reader task.** Quickstart and adoption.

**Problem.** Copying a template without a clear file boundary may overwrite existing project content or leave required files behind.

**Practice.** Identify what to copy, where it goes, and how to check the resulting project.

**Example (illustrative).** Copy the named files to the documented paths and replace the marked placeholders.

**Limits.** Respect reuse terms and existing target files. Identify merge conflicts, optional files and version-specific instructions; use a disposable consumer to check the path.

**Result to check.** A clean consumer checkout can use the copied content without pulling in unrelated files.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
