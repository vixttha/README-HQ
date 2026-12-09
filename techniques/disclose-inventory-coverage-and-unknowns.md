<!-- catalog
{
  "title": "Disclose inventory coverage and unknowns",
  "summary": "State the actual discovery scope, attempted resources, successful retrieval, inaccessible or incomplete results and unknown population. Do not treat an unseen resource as absent.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "sync"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An inventory or search result depends on credentials, query scope or partial retrieval."
}
-->

# Disclose inventory coverage and unknowns

**Use when.** An inventory or search result depends on credentials, query scope or partial retrieval.

**Problem.** An inventory or search result depends on credentials, query scope or partial retrieval. Readers may otherwise misinterpret the actual state or scope.

**Practice.** State the actual discovery scope, attempted resources, successful retrieval, inaccessible or incomplete results and unknown population. Do not treat an unseen resource as absent.

**Example.** Illustrative: 12 accessible repositories inspected; two requests failed; additional inaccessible repositories unknown.

**Limits.** Apply only if the target implements the described behavior. Keep private data and credentials out of public examples.

**Result to check.** Exercise limited permissions and an incomplete response, and confirm coverage is not described as exhaustive.

**Evidence.** [GitHub REST troubleshooting](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api) and [REST search](https://docs.github.com/en/rest/search/search) explain authorization and incomplete results; the README adaptation is proposed. No verified reader outcome.
