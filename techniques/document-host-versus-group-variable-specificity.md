<!-- catalog
{
  "title": "Document host versus group variable specificity",
  "summary": "Show the intended host-specific value and how to inspect effective configuration.",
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
  "use_when": "An inventory assigns different values at different grouping levels."
}
-->

# Document host versus group variable specificity

**Use when.** An inventory assigns different values at different grouping levels.

**Problem.** Operators apply a group-wide change expecting a host override to disappear.

**Practice.** Show the intended host-specific value and how to inspect effective configuration.

**Example (illustrative).** A lab host uses its own service port rather than the group default.

**Limits.** Inspect the effective nonsecret variables for an isolated host. Precedence depends on scope and invocation; command-line overrides are not automatically durable configuration. The example is illustrative, not an executed result.

**Result to check.** Inspect the selected test host's non-secret effective variables.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/playbooks_variables.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
