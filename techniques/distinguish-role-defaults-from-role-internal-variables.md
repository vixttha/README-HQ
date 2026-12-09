<!-- catalog
{
  "title": "Distinguish role defaults from role internal variables",
  "summary": "Document user-facing defaults and separately identify role-controlled values.",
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
  "use_when": "An Ansible role exposes configurable inputs."
}
-->

# Distinguish role defaults from role internal variables

**Use when.** An Ansible role exposes configurable inputs.

**Problem.** Consumers override a value in a location not intended for customization.

**Practice.** Document user-facing defaults and separately identify role-controlled values.

**Example (illustrative).** A service port is a role default while an internal path is implementation detail.

**Limits.** Inspect the effective nonsecret variables for an isolated host. Precedence depends on scope and invocation; command-line overrides are not automatically durable configuration. The example is illustrative, not an executed result.

**Result to check.** Override the documented input in a fixture and inspect the rendered result.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/playbooks_variables.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
