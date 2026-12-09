<!-- catalog
{
  "title": "Distinguish build backend from package runtime",
  "summary": "Name the actual backend and build requirements separately from what consumers need to run the package.",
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
  "use_when": "A Python project declares a build system separately from runtime dependencies."
}
-->

# Distinguish build backend from package runtime

**Use when.** A Python project declares a build system separately from runtime dependencies.

**Problem.** A Python project declares a build system separately from runtime dependencies. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the actual backend and build requirements separately from what consumers need to run the package.

**Example (illustrative).** A wheel is built by a declared backend while the installed package has different runtime requirements.

**Limits.** A backend may discover additional build requirements. A successful source build does not demonstrate that every runtime dependency is present. The example is illustrative, not an executed result.

**Result to check.** Inspect `[build-system]` and `[project]` in the fixture's pyproject.toml; build in isolation, install the resulting wheel into a fresh environment, and run the documented import or command. Record build-only and installed dependencies separately.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#declaring-build-system-dependencies-the-build-system-table). Build system requirements and project dependencies are separately declared. Live reference; target execution and README adoption remain unverified.
