<!-- catalog
{
  "title": "Document log rotation and active file identity",
  "summary": "Explain which file is active and how historical segments can be found through the supported route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A logging system rotates files during operation."
}
-->

# Document log rotation and active file identity

**Use when.** A logging system rotates files during operation.

**Problem.** A rotated log can be mistaken for the active file, leading responders to inspect outdated or incomplete evidence.

**Practice.** Explain which file is active and how historical segments can be found through the supported route.

**Example (illustrative).** A fixture log moves to a rotated segment after the configured threshold.

**Limits.** Do not assume name order identifies current contents across handlers or platforms. Test only disposable files; do not truncate operational logs. The example is illustrative, not an executed result.

**Result to check.** Configure a bounded disposable log with the target's supported rotation route. Emit identifiable synthetic markers across a rollover and inspect the active path, archive names and subsequent writes.

**Evidence.** [Python 3.12 handler reference](https://docs.python.org/3.12/library/logging.handlers.html#rotatingfilehandler). Rotation behavior depends on the actual handler and configuration; the Python reference is a concrete example, not a universal contract. Edition-specific reference, not a commit pin; target execution and README adoption remain unverified.
