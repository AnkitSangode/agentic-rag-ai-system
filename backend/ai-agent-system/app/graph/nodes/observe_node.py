def observe_node(state):
    steps = state.get("intermediate_steps", [])
    
    new_step = {
        "action": state["agent_action"],
        "result": state.get("last_result"),
    }

    steps.append(new_step)

    log_entry = f"Step {len(steps)}: {new_step}"

    logs = state.get("logs", [])
    logs.append(log_entry)

    return {
        "intermediate_steps": steps,
        "iteration_count": state.get("iteration_count", 0) + 1,
        "logs": logs
    }