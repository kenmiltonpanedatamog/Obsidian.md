# Agent Topology

**Agent topology** is the structural graph defining how agents in a [[multi-agent system]] are arranged, which roles they hold, and which communication channels or handoffs connect them. It governs how [[context window|context windows]] and attention are allocated across a problem.

- Common patterns include **orchestrator-worker** hierarchies, flat **peer meshes/swarms**, and **evaluator-optimizer** feedback loops.
- Prevents goal and tool collisions while trading off single-agent simplicity against multi-agent coordination overhead.
- Following [[AI/concepts/the bitter lesson]], static user-defined sub-agent files are giving way to dynamic workflows designed by the model itself.

Related: [[multi-agent system]], [[ai agent]], [[context window]], [[AI/concepts/the bitter lesson]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Cisco](https://www.cisco.com), [Google](https://www.google.com)
