<!-- catalog
{
  "title": "Distinguish optional extras from mandatory dependencies",
  "summary": "Map actual extras to their declared dependency groups and explain which install expression requests each.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "python-packaging",
    "research-expansion",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Python package exposes named dependency extras."
}
-->

# Distinguish optional extras from mandatory dependencies

**Use when.** A Python package exposes named dependency extras.

**Problem.** A reader may install an unnecessary extra or omit a package required by the optional feature because the base dependencies and named extras are not distinguished.

**Practice.** Map actual extras to their declared dependency groups and explain which install expression requests each.

**Example (illustrative).** A GUI extra installs its declared optional packages while the base remains usable.

**Limits.** An extra is not automatically a runtime switch or an independently supported combination. Test the actual feature, not merely package installation. The example is illustrative, not an executed result.

**Result to check.** Compare the package metadata and installed dependencies in separate clean base and extra fixture environments. Run a documented feature-specific import or command in each, recording the extra name and resolved dependencies.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#dependencies-optional-dependencies). Extras select additional dependency declarations associated with named features. Live reference; target execution and README adoption remain unverified.

**Related technique.** [show how to enable optional capabilities](show-how-to-enable-optional-capabilities.md). The general technique explains how to reach optional capabilities; this Python specialization identifies the declared extra, dependency groups and actual installation expression.
