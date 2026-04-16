from app.tools.tool_registry import TOOLS


def act_node(state):
    """
    Executes the selected tool and updates the agent state.
    """

    action = state.get("agent_action", {})

    tool_name = action.get("tool")
    tool_input = action.get("input", {})

    print(f"\n🔧 ACT NODE CALLED")
    print(f"Tool selected: {tool_name}")
    print(f"Tool input: {tool_input}")

    # 🔥 Step 1 — Handle invalid tool
    if tool_name not in TOOLS:
        print(f"⚠️ Invalid tool: {tool_name}")

        return {
            "logs": state.get("logs", []) + [f"Invalid tool: {tool_name}"],

            # force fallback to generate
            "agent_action": {
                "tool": "generate",
                "input": {"query": state.get("query")}
            },

            # increment iteration
            "iteration_count": state.get("iteration_count", 0) + 1
        }

    # 🔥 Step 2 — Execute tool
    tool = TOOLS[tool_name]

    try:
        result = tool.run(tool_input)
        print(f"✅ Tool '{tool_name}' executed successfully")

    except Exception as e:
        print(f"❌ Tool execution failed: {str(e)}")

        return {
            "logs": state.get("logs", []) + [f"Tool error: {str(e)}"],

            "agent_action": {
                "tool": "generate",
                "input": {"query": state.get("query")}
            },

            "iteration_count": state.get("iteration_count", 0) + 1
        }

    # 🔥 Step 3 — Store intermediate step
    new_step = {
        "action": action,
        "result": result
    }

    updated_steps = state.get("intermediate_steps", []) + [new_step]

    print(f"📦 Stored intermediate step. Total steps: {len(updated_steps)}")

    # 🔥 Step 4 — Return updated state
    return {
        "intermediate_steps": updated_steps,
        "iteration_count": state.get("iteration_count", 0) + 1,
        "logs": state.get("logs", []) + [
            f"Step {state.get('iteration_count', 0) + 1}: {new_step}"
        ]
    }