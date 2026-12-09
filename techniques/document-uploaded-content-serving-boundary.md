<!-- catalog
{
  "title": "Document uploaded content serving boundary",
  "summary": "Explain that uploaded content is untrusted and route serving to the supported non-executing storage path.",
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
  "use_when": "An application stores files supplied by users."
}
-->

# Document uploaded content serving boundary

**Use when.** An application stores files supplied by users.

**Problem.** Operators may treat uploads as trusted executable assets.

**Practice.** Explain that uploaded content is untrusted and route serving to the supported non-executing storage path.

**Example (illustrative).** User attachments are served as data through the configured media service.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the serving configuration and validate a harmless sample upload.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
