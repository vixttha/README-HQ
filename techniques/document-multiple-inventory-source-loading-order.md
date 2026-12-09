<!-- catalog
{
  "title": "Document multiple inventory source loading order",
  "summary": "Name the intended source order and show how to inspect the merged result.",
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
  "use_when": "An Ansible invocation merges several inventories."
}
-->

# Document multiple inventory source loading order

**Use when.** An Ansible invocation merges several inventories.

**Problem.** Conflicting host variables can surprise operators.

**Practice.** Name the intended source order and show how to inspect the merged result.

**Example (illustrative).** A shared base inventory is loaded before a lab-specific overlay.

**Limits.** Use a disposable inventory and inspect selected hosts before execution. Dynamic discovery and source merging may require authorized credentials; do not contact unintended production hosts. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective non-secret variables for a test host.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/intro_inventory.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
