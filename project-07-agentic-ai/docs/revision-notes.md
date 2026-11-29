# Revision notes
- Agent: model chooses an action; tools execute bounded operations.
- Router: selects a tool label based on intent; deterministic validation limits available actions.
- LangGraph: explicit state, nodes, conditional edges and termination.
- Workflow vs agent: fixed workflow always retrieves; routing agent chooses among tools.
- This lab uses prompted classification, not native function calling, multi-step planning, or autonomous reasoning loops.
- Evaluate routing accuracy, tool success, groundedness, latency, and failure handling separately.
- Next: MCP standardizes tool discovery and invocation.
