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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Invoke the correct interpreter on each supported platform.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/venv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
