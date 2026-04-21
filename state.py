from typing import List, Dict, Any, Literal, TypedDict

class State(TypedDict, total=False):
    messages: List[Dict[str, str]]
    question: str
    context: str
    answer: str
    current_step: str
    step_descriptions: List[str]
    agent_actions: List[Dict[str, Any]]
    agent_observations: List[Dict[str, Any]]
    task_status: Literal['not_started', 'in_progress', 'completed']
