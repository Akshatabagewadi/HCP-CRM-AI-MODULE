"""
Builds the LangGraph graph for the AI Assistant.

Flow:
    START -> agent -> (tools? -> agent)* -> END

The `agent` node calls the Groq gemma2-9b-it model (bound with our 5 tools).
If the model responds with tool_calls, we route to the `tools` node which
executes them against the real DB, appends ToolMessages, and loops back to
`agent` so the model can read the tool results and produce a final natural
language reply.
"""
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from sqlalchemy.orm import Session

from app.agent.llm import get_llm
from app.agent.state import AgentState
from app.agent.tools import build_tools

SYSTEM_PROMPT = """You are an AI assistant embedded in a pharma CRM's \
"Log Interaction" screen for Healthcare Professional (HCP) engagement reps.

You help the rep log interactions using natural language instead of \
filling out a form manually. You can:
- search_hcp: find the HCP the rep is talking about
- generate_summary: turn a voice note / free-text description into a \
concise summary and detect sentiment
- suggest_follow_up: recommend follow-up tasks
- log_interaction: persist a new interaction record once you have enough \
information (at minimum an HCP)
- edit_interaction: patch a previously logged interaction

Be proactive: extract entities (HCP name, interaction type, topics, \
materials shared, samples distributed, attendees) from what the rep tells \
you, and call the appropriate tools. Always resolve the HCP with \
search_hcp before calling log_interaction if you don't already have an id. \
After logging or editing, briefly confirm what was saved in plain English. \
Keep replies short and professional."""


def build_graph(db: Session, ctx: dict):
    llm = get_llm()
    tools = build_tools(db, ctx)
    llm_with_tools = llm.bind_tools(tools)

    def agent_node(state: AgentState):
        messages = state["messages"]
        if not any(isinstance(m, SystemMessage) for m in messages):
            messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    graph = StateGraph(AgentState)
    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(tools))

    graph.add_edge(START, "agent")
    graph.add_conditional_edges("agent", tools_condition, {"tools": "tools", END: END})
    graph.add_edge("tools", "agent")

    return graph.compile()
