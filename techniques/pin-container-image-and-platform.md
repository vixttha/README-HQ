<!-- catalog
{
  "title": "Pin a container image and platform",
  "summary": "Identify the immutable image digest and platform used by an example.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "containers"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A container tag may resolve to different image bytes or architectures."
}
-->

# Pin a container image and platform

**Use when.** A container tag may resolve to different image bytes or architectures.

**Problem.** A container tag may resolve to different image bytes or architectures. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Show the image digest, architecture and pull/run command; explain when a multi-platform index is used.

**Example (illustrative).** Illustrative: use an actual published image digest and explicitly state linux/amd64 when required.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can select the matching image and distinguish a tag from a digest.

**Evidence.** Research leads, not a verified reader outcome: [Docker image digests](https://docs.docker.com/dhi/explore/security-concepts/digests)
