<!-- catalog
{
  "title": "Explain browser test base URL selection",
  "summary": "Name the effective base URL and ensure a local test cannot silently become a production operation.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "browser-testing",
    "research-expansion",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser test uses relative navigation paths."
}
-->

# Explain browser test base URL selection

**Use when.** A browser test uses relative navigation paths.

**Problem.** A browser test uses relative navigation paths. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the effective base URL and ensure a local test cannot silently become a production operation.

**Example (illustrative).** A fixture navigates relative to its dedicated local test server.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect resolved navigation destinations and the configured server identity.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
