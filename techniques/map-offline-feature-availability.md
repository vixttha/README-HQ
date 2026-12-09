<!-- catalog
{
  "title": "Map offline feature availability",
  "summary": "List which operations work offline, need prior preparation, or require connectivity; distinguish cached content from queued actions.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "pwa"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Offline behavior differs by task."
}
-->

# Map offline feature availability

**Use when.** Offline behavior differs by task.

**Problem.** Offline behavior differs by task. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** List which operations work offline, need prior preparation, or require connectivity; distinguish cached content from queued actions.

**Example (illustrative).** Previously viewed pages remain available while account synchronization does not.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Disconnect the network and try each advertised task independently.

**Evidence.** Primary guidance: [offline documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation). This is a proposed README adaptation, not an independently observed reader outcome.
