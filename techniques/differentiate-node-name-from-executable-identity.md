<!-- catalog
{
  "title": "Differentiate node name from executable identity",
  "summary": "Show executable names and resolved node names separately.",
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
  "use_when": "Multiple instances run the same executable."
}
-->

# Differentiate node name from executable identity

**Use when.** Multiple instances run the same executable.

**Problem.** Readers identify the wrong runtime component.

**Practice.** Show executable names and resolved node names separately.

**Example (illustrative).** Two simulated sensors run one executable under unique names.

**Limits.** Use the ROS distribution, namespace and graph configuration actually supported. Graph discovery is not physical readiness; use simulation or approved equipment and do not actuate hardware merely to demonstrate discovery. The example is illustrative, not an executed result.

**Result to check.** Inspect the running graph in simulation.

**Evidence.** [Primary research lead](https://github.com/ros2/ros2_documentation/blob/rolling/source/ROS-Framework/About-Nodes.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
