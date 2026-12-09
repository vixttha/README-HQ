<!-- catalog
{
  "title": "Distinguish static inventory from dynamic discovery",
  "summary": "Label each route and the credentials or environment needed for dynamic discovery.",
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
  "use_when": "A project can use files or a discovery plugin for inventory."
}
-->

# Distinguish static inventory from dynamic discovery

**Use when.** A project can use files or a discovery plugin for inventory.

**Problem.** Readers assume a static sample represents current infrastructure.

**Practice.** Label each route and the credentials or environment needed for dynamic discovery.

**Example (illustrative).** A local fixture is static while a cloud inventory discovers eligible instances.

**Limits.** Use a disposable inventory and inspect selected hosts before execution. Dynamic discovery and source merging may require authorized credentials; do not contact unintended production hosts. The example is illustrative, not an executed result.

**Result to check.** Inspect the fixture and separately verify discovery scope in a test account.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/intro_inventory.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
