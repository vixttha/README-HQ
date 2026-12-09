<!-- catalog
{
  "title": "Document virtual environment executable layout across platforms",
  "summary": "Show platform-specific executable locations.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-venv",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A repository supports multiple operating systems."
}
-->

# Document virtual environment executable layout across platforms

**Use when.** A repository supports multiple operating systems.

**Problem.** Readers use a POSIX interpreter path on Windows.

**Practice.** Show platform-specific executable locations.

**Example (illustrative).** The environment uses bin on POSIX and Scripts on Windows.

**Limits.** Use the documented base Python version and platform. A virtual environment is generally recreated from declared dependencies; activation is optional when invoking its interpreter directly and paths may not be portable. The example is illustrative, not an executed result.

**Result to check.** Invoke the correct interpreter on each supported platform.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/venv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
