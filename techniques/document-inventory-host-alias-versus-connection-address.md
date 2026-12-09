<!-- catalog
{
  "title": "Document inventory host alias versus connection address",
  "summary": "Show inventory identity and connection destination in a fictional example.",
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
  "use_when": "An inventory names hosts differently from their network addresses."
}
-->

# Document inventory host alias versus connection address

**Use when.** An inventory names hosts differently from their network addresses.

**Problem.** Readers target an alias as if it were a resolvable hostname.

**Practice.** Show inventory identity and connection destination in a fictional example.

**Example (illustrative).** Inventory name app-test refers to an address provided in local configuration.

**Limits.** Use a disposable inventory and inspect selected hosts before execution. Dynamic discovery and source merging may require authorized credentials; do not contact unintended production hosts. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective inventory without contacting production hosts.

**Evidence.** [Primary research lead](https://docs.ansible.com/projects/ansible/latest/user_guide/intro_inventory.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
