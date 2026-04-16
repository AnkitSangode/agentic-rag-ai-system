from app.memory.vector_memory import store_memory
def update_memory(state, user_query, assistant_response):
    history = state.get("history", [])

    history.append({"role": "user", "content": user_query})
    history.append({"role": "assistant", "content": assistant_response})

    return history




def save_conversation(user_id, query, answer):
    if len(query) < 10:
        return

    text = f"User asked about: {query}\nAnswer: {answer}"

    store_memory(user_id, text)