<!-- catalog
{
  "title": "Document extra variable override scope",
  "summary": "Label command-line overrides as invocation-specific and document the durable alternative.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "ansible-variables",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A playbook supports command-line variable overrides."
}
-->

# Document extra variable override scope

**Use when.** A playbook supports command-line variable overrides.

**Problem.** A one-off run behaves differently from versioned inventory configuration.

**Practice.** Label command-line overrides as invocation-specific and document the durable alternative.

**Example (illustrative).** A temporary test port is passed for one run; the inventory remains unchanged.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare the effective test value and the unchanged inventory file.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/playbooks_variables.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
