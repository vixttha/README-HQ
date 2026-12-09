<!-- catalog
{
  "title": "Distinguish dry run prediction from actual execution evidence",
  "summary": "Label simulation output separately from applied-state evidence.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "ansible-check",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A configuration workflow reports proposed changes."
}
-->

# Distinguish dry run prediction from actual execution evidence

**Use when.** A configuration workflow reports proposed changes.

**Problem.** Readers cite predictions as proof of completed changes.

**Practice.** Label simulation output separately from applied-state evidence.

**Example (illustrative).** A predicted file update is not a completed file write.

**Limits.** Check mode and diff support vary by module, task and configuration. Use a disposable inventory; dry-run output cannot prove applied changes, and sensitive values must not appear in diffs. The example is illustrative, not an executed result.

**Result to check.** Compare check output with a controlled applied fixture.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [Preview changes before applying them](preview-changes-before-applying-them.md). The linked technique explains how to navigate preview and apply; this record labels the evidence boundary, which remains important even if the reader never applies the change.
