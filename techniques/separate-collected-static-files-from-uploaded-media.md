<!-- catalog
{
  "title": "Separate collected static files from uploaded media",
  "summary": "Document the separate roots, collection operation and data preservation expectations.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "django-production",
    "research-expansion",
    "expansion-v014",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Django deployment serves both static assets and user uploads."
}
-->

# Separate collected static files from uploaded media

**Use when.** A Django deployment serves both static assets and user uploads.

**Problem.** Readers overwrite user content when rebuilding static assets.

**Practice.** Document the separate roots, collection operation and data preservation expectations.

**Example (illustrative).** Deploy collects CSS into a static directory while uploads remain on independent storage.

**Limits.** Use the intended settings module and isolated test deployment. Development mail, host validation and static/media routes are not production evidence; never expose live credentials or user uploads. The example is illustrative, not an executed result.

**Result to check.** Inspect the two locations after a disposable deployment.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
