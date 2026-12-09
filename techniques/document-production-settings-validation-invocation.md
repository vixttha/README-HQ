<!-- catalog
{
  "title": "Document production settings validation invocation",
  "summary": "Give the deployment check with the actual settings selection and explain its scope.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A Django project has separate development and production settings."
}
-->

# Document production settings validation invocation

**Use when.** A Django project has separate development and production settings.

**Problem.** A default check can miss production-only misconfiguration.

**Practice.** Give the deployment check with the actual settings selection and explain its scope.

**Example (illustrative).** Run manage.py check --deploy with the production settings module.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Verify the check reports the intended settings environment.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
