<!-- catalog
{
  "title": "Snapshot source identity",
  "summary": "Record the origin and digest of frozen README or asset bytes when exact archival identity matters.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification"
  ],
  "aliases": [
    "archive digest and origin"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A historical README or visual must be traceable to exact source bytes."
}
-->

# Snapshot source identity

**Use when.** A historical README or visual must be traceable to exact source bytes.

**Reader task.** Verification and trust.

**Problem.** A frozen document or asset may become impossible to identify if its origin and exact bytes are not recorded.

**Practice.** Record the origin and digest of frozen README or asset bytes when exact archival identity matters.

**Example (illustrative).** Record the original README’s commit, path, and SHA-256 beside the frozen copy.

**Limits.** Record the actual source revision, path and digest algorithm; distinguish content identity from authorship or publication rights.

**Result to check.** The stored bytes match the recorded digest and the source location resolves.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
