<!-- catalog
{
  "title": "Document package metadata project URLs",
  "summary": "Map metadata labels to their intended destination and confirm consistency with the README routes.",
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
  "use_when": "A package registry exposes links derived from metadata."
}
-->

# Document package metadata project URLs

**Use when.** A package registry exposes links derived from metadata.

**Problem.** A package registry exposes links derived from metadata. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Map metadata labels to their intended destination and confirm consistency with the README routes.

**Example (illustrative).** Documentation and issue tracker URLs lead to different actual destinations.

**Limits.** Registry presentation may normalize labels differently. Do not treat a URL appearing in metadata as evidence the destination is accessible or current. The example is illustrative, not an executed result.

**Result to check.** Inspect built wheel METADATA Project-URL fields and compare with the README's support, documentation and source destinations. Check that each authorized destination matches the intended label.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#urls). Project URL metadata associates labels with URLs. Live reference; target execution and README adoption remain unverified.
