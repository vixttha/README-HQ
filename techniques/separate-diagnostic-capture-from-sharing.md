<!-- catalog
{
  "title": "Separate diagnostic capture from sharing",
  "summary": "Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route.",
  "tasks": [
    "first-result",
    "handoff"
  ],
  "tags": [
    "troubleshooting"
  ],
  "aliases": [
    "review support diagnostics"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Support may ask for logs or a bundle containing local details."
}
-->

# Separate diagnostic capture from sharing

**Use when.** Support may ask for logs or a bundle containing local details.

**Reader task.** First result and recovery.

**Problem.** A diagnostic bundle may contain secrets or personal details that should not be sent automatically.

**Practice.** Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. Docker distinguishes diagnostic capture and upload. Atlassian documents support-bundle anonymization.

**Example (illustrative).** Generate a local bundle, review filenames and redact identifiers, then upload through support.

**Limits.** Describe local capture, inspection and redaction separately. Share only approved minimum evidence through the supported private route where necessary.

**Result to check.** A tester can produce and inspect the bundle before any transfer.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [Docker Desktop diagnostics](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/) · [Atlassian support-bundle guidance](https://support.atlassian.com/jira/kb/anonymize-jira-support-zip-data/)
