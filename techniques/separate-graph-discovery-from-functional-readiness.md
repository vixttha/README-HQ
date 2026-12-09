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

**Limits.** Use the ROS distribution, namespace and graph configuration actually supported. Graph discovery is not physical readiness; use simulation or approved equipment and do not actuate hardware merely to demonstrate discovery. The example is illustrative, not an executed result.

**Result to check.** Observe the graph and readiness output separately.

**Evidence.** [Primary research lead](https://github.com/ros2/ros2_documentation/blob/rolling/source/ROS-Framework/About-Nodes.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [Give a readiness check before the first request](give-a-readiness-check-before-the-first-request.md). This record distinguishes ROS graph discovery from functional readiness, which needs its own safe observation.
