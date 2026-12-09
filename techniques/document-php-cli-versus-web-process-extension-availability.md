<!-- catalog
{
  "title": "Document PHP CLI versus web process extension availability",
  "summary": "Give a safe verification route for each actual execution context.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "composer-platform",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An application runs in both command-line and web PHP contexts."
}
-->

# Document PHP CLI versus web process extension availability

**Use when.** An application runs in both command-line and web PHP contexts.

**Problem.** A CLI check succeeds while the web process lacks an extension.

**Practice.** Give a safe verification route for each actual execution context.

**Example (illustrative).** The CLI and web process report their supported PHP versions and required extensions separately.

**Limits.** Inspect both the modeled dependency platform and the actual runtime context. A successful dependency solve does not prove installed extensions or interpreter compatibility in the deployed process. The example is illustrative, not an executed result.

**Result to check.** Inspect a controlled runtime check in both contexts.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/articles/composer-platform-dependencies.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
