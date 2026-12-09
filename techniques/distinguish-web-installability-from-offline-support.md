<!-- catalog
{
  "title": "Distinguish web installability from offline support",
  "summary": "State install requirements and offline capability separately instead of equating a home screen icon with full offline behavior.",
  "tasks": [
    "overview",
    "quickstart"
  ],
  "tags": [
    "pwa"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A web app can be installed but not necessarily used offline."
}
-->

# Distinguish web installability from offline support

**Use when.** A web app can be installed but not necessarily used offline.

**Problem.** A web app can be installed but not necessarily used offline. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State install requirements and offline capability separately instead of equating a home screen icon with full offline behavior.

**Example (illustrative).** An installable app opens standalone but its search still requires network.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Test installation and network-disconnected tasks independently.

**Evidence.** Primary guidance: [pwa documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable). This is a proposed README adaptation, not an independently observed reader outcome.
