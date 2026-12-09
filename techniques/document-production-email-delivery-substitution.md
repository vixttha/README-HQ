<!-- catalog
{
  "title": "Document production email delivery substitution",
  "summary": "Name the development and production delivery paths and give a test-recipient check.",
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
  "use_when": "A web application uses a local email backend during development."
}
-->

# Document production email delivery substitution

**Use when.** A web application uses a local email backend during development.

**Problem.** A successful local demo does not prove external delivery.

**Practice.** Name the development and production delivery paths and give a test-recipient check.

**Example (illustrative).** Development messages go to console; staging uses an approved test inbox.

**Limits.** Use the intended settings module and isolated test deployment. Development mail, host validation and static/media routes are not production evidence; never expose live credentials or user uploads. The example is illustrative, not an executed result.

**Result to check.** Send a test message through the configured non-production service.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
