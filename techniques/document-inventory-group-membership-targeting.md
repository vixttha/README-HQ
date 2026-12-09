<!-- catalog
{
  "title": "Document inventory group membership targeting",
  "summary": "Link the group definitions and show a list-hosts preview before execution.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "ansible-inventory",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A playbook operates on selected host groups."
}
-->

# Document inventory group membership targeting

**Use when.** A playbook operates on selected host groups.

**Problem.** Readers cannot tell which hosts a play targets.

**Practice.** Link the group definitions and show a list-hosts preview before execution.

**Example (illustrative).** The web group contains two disposable test hosts.

**Limits.** Use a disposable inventory and inspect selected hosts before execution. Dynamic discovery and source merging may require authorized credentials; do not contact unintended production hosts. The example is illustrative, not an executed result.

**Result to check.** Run the host listing and compare the documented scope.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/intro_inventory.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
