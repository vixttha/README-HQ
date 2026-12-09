<!-- catalog
{
  "title": "Distinguish distribution name from namespace package structure",
  "summary": "Explain which distribution provides each importable portion and which namespace is shared.",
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
  "use_when": "A project uses a shared or namespace import layout."
}
-->

# Distinguish distribution name from namespace package structure

**Use when.** A project uses a shared or namespace import layout.

**Problem.** A project uses a shared or namespace import layout. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain which distribution provides each importable portion and which namespace is shared.

**Example (illustrative).** Two separately installed distributions contribute different subpackages under one namespace.

**Limits.** Do not infer an installation command from an import name. Namespace mappings may be incomplete for editable installations; validate the actual imported portions. The example is illustrative, not an executed result.

**Result to check.** Install only the authorized fixture distributions in a clean environment. Compare `importlib.metadata.packages_distributions()` with the documented distribution names and import the required namespace portions. Report ambiguous or missing mappings.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/discussions/distribution-package-vs-import-package/). Distribution names and import names are different namespaces; one import namespace may involve multiple distributions. Live reference; target execution and README adoption remain unverified.
