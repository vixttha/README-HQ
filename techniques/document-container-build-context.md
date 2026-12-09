<!-- catalog
{
  "title": "Document container build context",
  "summary": "Show the actual context root and Dockerfile location and identify inputs excluded by ignore rules.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "containers",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The same Dockerfile can be built from different context paths."
}
-->

# Document container build context

**Use when.** The same Dockerfile can be built from different context paths.

**Problem.** The same Dockerfile can be built from different context paths. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Show the actual context root and Dockerfile location and identify inputs excluded by ignore rules.

**Example (illustrative).** Build from the repository root with a Dockerfile under deploy, if that is the intended context.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Build from a clean checkout and inspect whether required fixture files are present.

**Evidence.** Primary guidance: [docker documentation](https://docs.docker.com/build/concepts/context/). This is a proposed README adaptation, not an independently observed reader outcome.
