def should_continue(state):
    action = state["agent_action"]["tool"]

    # 🔥 if model decides to answer
    if action == "generate":
        return "generate"

    # 🔥 safety stop (VERY IMPORTANT)
    if state.get("iteration_count", 0) >= state.get("max_iterations", 3):
        print("⚠️ Max iterations reached → forcing generate")
        return "generate"

    return "act"