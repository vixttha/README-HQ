<!-- catalog
{
  "title": "Document container runtime user and writable paths",
  "summary": "State the expected runtime identity and locations needing write access; link the actual image configuration.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "containers",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An image runs with a particular user and persistence layout."
}
-->

# Document container runtime user and writable paths

**Use when.** An image runs with a particular user and persistence layout.

**Problem.** An image runs with a particular user and persistence layout. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State the expected runtime identity and locations needing write access; link the actual image configuration.

**Example (illustrative).** A non-root image writes to its documented mounted data directory.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Run with the advertised identity and a disposable mount and observe a successful write.

**Evidence.** Primary guidance: [stages documentation](https://docs.docker.com/guides/lab-building-images/). This is a proposed README adaptation, not an independently observed reader outcome.
