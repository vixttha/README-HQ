<!-- catalog
{
  "title": "Map robot node responsibilities to graph interfaces",
  "summary": "List each node and the topics, services or actions it owns.",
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
  "use_when": "A robotics application contains cooperating nodes."
}
-->

# Map robot node responsibilities to graph interfaces

**Use when.** A robotics application contains cooperating nodes.

**Problem.** Readers cannot understand component boundaries.

**Practice.** List each node and the topics, services or actions it owns.

**Example (illustrative).** A sensor node publishes readings and a monitor subscribes.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare the diagram with a simulation graph.

**Evidence.** [Primary research lead](https://github.com/ros2/ros2_documentation/blob/rolling/source/ROS-Framework/About-Nodes.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
