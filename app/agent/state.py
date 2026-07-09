"""
Shared state that flows through every node of the LangGraph graph.
`messages` accumulates the conversation (with tool calls/results);
`form_state` is the structured JSON the agent has extracted so far and is
what the frontend syncs back into the left-panel form after each turn.
"""
from typing import Annotated, Any, Optional, TypedDict

from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    session_id: str
    active_hcp_id: Optional[str]
    active_interaction_id: Optional[str]
    form_state: dict[str, Any]
