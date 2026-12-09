<!-- catalog
{
  "title": "Separate graph discovery from functional readiness",
  "summary": "Document discovery and a separate safe readiness check.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "ros-nodes",
    "research-expansion",
    "expansion-v017",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A node becomes visible before its subsystem is ready."
}
-->

# Separate graph discovery from functional readiness

**Use when.** A node becomes visible before its subsystem is ready.

**Problem.** Readers equate discovery with health.

**Practice.** Document discovery and a separate safe readiness check.

**Example (illustrative).** A simulator node appears before loading its scene.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Observe the graph and readiness output separately.

**Evidence.** [Primary research lead](https://github.com/ros2/ros2_documentation/blob/rolling/source/ROS-Framework/About-Nodes.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
