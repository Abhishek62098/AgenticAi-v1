from state import State

def router(state: State) -> str:
    """Route to the next node based on current state"""
    current_step = state.get("current_step")
    
    if current_step == "retrieve":
        return "generate"
    elif current_step == "generate":
        return "end"
    else:
        return "retrieve"
