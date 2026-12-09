<!-- catalog
{
  "title": "Differentiate reserved concurrency from preinitialized capacity",
  "summary": "Describe reserved limits separately from provisioned environments.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-concurrency",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Function concurrency settings serve different purposes."
}
-->

# Differentiate reserved concurrency from preinitialized capacity

**Use when.** Function concurrency settings serve different purposes.

**Problem.** Readers assume a reservation eliminates cold starts.

**Practice.** Describe reserved limits separately from provisioned environments.

**Example (illustrative).** A reservation protects capacity while provisioning prepares instances.

**Limits.** Use the applicable regional/account quota and function configuration. Reservation, provisioning and throttling have different effects; avoid load tests against live systems or assuming cold-start elimination. The example is illustrative, not an executed result.

**Result to check.** Inspect both settings independently.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
