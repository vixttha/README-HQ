<!-- catalog
{
  "title": "Document sensitive diff output suppression",
  "summary": "Describe where the project suppresses diffs for sensitive tasks.",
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
  "use_when": "A configuration tool displays before and after file contents."
}
-->

# Document sensitive diff output suppression

**Use when.** A configuration tool displays before and after file contents.

**Problem.** Diagnostic diffs may expose secrets.

**Practice.** Describe where the project suppresses diffs for sensitive tasks.

**Example (illustrative).** A credential template disables content diffs.

**Limits.** Check mode and diff support vary by module, task and configuration. Use a disposable inventory; dry-run output cannot prove applied changes, and sensitive values must not appear in diffs. The example is illustrative, not an executed result.

**Result to check.** Run a redacted fixture and inspect logs for sensitive data.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
