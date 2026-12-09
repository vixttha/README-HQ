<!-- catalog
{
  "title": "Document browser storage eviction risk",
  "summary": "Distinguish best-effort persistence from a backup; name supported export and restoration routes where they exist.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "pwa"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Browser storage is used for valuable local data."
}
-->

# Document browser storage eviction risk

**Use when.** Browser storage is used for valuable local data.

**Problem.** Browser storage is used for valuable local data. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Distinguish best-effort persistence from a backup; name supported export and restoration routes where they exist.

**Example (illustrative).** Local notes can be removed by site-data clearing or eviction; export important work if supported.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Test a disposable export and recovery without clearing real user data.

**Evidence.** Primary guidance: [quota documentation](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria). This is a proposed README adaptation, not an independently observed reader outcome.
