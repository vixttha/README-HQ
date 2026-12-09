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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect a controlled runtime check in both contexts.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/articles/composer-platform-dependencies.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
