<!-- catalog
{
  "title": "Describe dry run module coverage limitations",
  "summary": "List relevant module support and skipped prediction boundaries.",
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
  "use_when": "An automation framework supports check mode selectively."
}
-->

# Describe dry run module coverage limitations

**Use when.** An automation framework supports check mode selectively.

**Problem.** Readers assume every task predicts its changes.

**Practice.** List relevant module support and skipped prediction boundaries.

**Example (illustrative).** A test task without check-mode support produces no prediction.

**Limits.** Check mode and diff support vary by module, task and configuration. Use a disposable inventory; dry-run output cannot prove applied changes, and sensitive values must not appear in diffs. The example is illustrative, not an executed result.

**Result to check.** Inspect task outcomes in a disposable check run.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
