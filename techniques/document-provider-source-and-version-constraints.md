<!-- catalog
{
  "title": "Document provider source and version constraints",
  "summary": "State provider source addresses, compatible constraints and how they relate to the consuming root module.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "terraform"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Infrastructure modules depend on registry providers."
}
-->

# Document provider source and version constraints

**Use when.** Infrastructure modules depend on registry providers.

**Problem.** Infrastructure modules depend on registry providers. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State provider source addresses, compatible constraints and how they relate to the consuming root module.

**Example (illustrative).** An example declares a named provider and the minimum compatible version, without claiming universal compatibility.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Initialize a disposable configuration with a supported provider selection.

**Evidence.** Primary guidance: [tf documentation](https://developer.hashicorp.com/terraform/language/providers/requirements). This is a proposed README adaptation, not an independently observed reader outcome.
