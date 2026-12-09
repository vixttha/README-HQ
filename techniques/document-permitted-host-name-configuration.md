<!-- catalog
{
  "title": "Document permitted host name configuration",
  "summary": "List the intended hostnames and where operators configure them.",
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
  "use_when": "An HTTP deployment restricts accepted hosts."
}
-->

# Document permitted host name configuration

**Use when.** An HTTP deployment restricts accepted hosts.

**Problem.** A correctly running process rejects requests addressed to an undocumented hostname.

**Practice.** List the intended hostnames and where operators configure them.

**Example (illustrative).** The staging hostname is explicitly permitted in staging settings.

**Limits.** Use the intended settings module and isolated test deployment. Development mail, host validation and static/media routes are not production evidence; never expose live credentials or user uploads. The example is illustrative, not an executed result.

**Result to check.** Request the service using an approved test hostname.

**Evidence.** [Primary research lead](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
