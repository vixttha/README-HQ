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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the two locations after a disposable deployment.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
