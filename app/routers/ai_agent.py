"""
Exposes the AI Assistant chat endpoint used by the right-hand panel.
Each call:
  1. loads prior chat history for the session (for conversational memory)
  2. runs the LangGraph agent with the new user message
  3. persists both the user message and assistant reply
  4. returns the reply plus any structured `form_state` updates so the
     frontend can live-sync the left-panel form fields
"""
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, schemas
from app.agent.graph import build_graph
from app.database import get_db

router = APIRouter(prefix="/api/agent", tags=["AI Agent"])


@router.post("/chat", response_model=schemas.ChatResponse)
def chat(request: schemas.ChatRequest, db: Session = Depends(get_db)):
    # Reconstruct short conversational memory
    history = crud.get_chat_history(db, request.session_id, limit=20)
    messages = []
    for m in history:
        if m.role == "user":
            messages.append(HumanMessage(content=m.content))
        else:
            messages.append(AIMessage(content=m.content))
    messages.append(HumanMessage(content=request.message))

    ctx = {"form_state": {}}
    if request.active_hcp_id:
        ctx["form_state"]["hcp_id"] = str(request.active_hcp_id)
    if request.active_interaction_id:
        ctx["form_state"]["interaction_id"] = str(request.active_interaction_id)

    graph = build_graph(db, ctx)
    result = graph.invoke(
        {
            "messages": messages,
            "session_id": request.session_id,
            "active_hcp_id": str(request.active_hcp_id) if request.active_hcp_id else None,
            "active_interaction_id": (
                str(request.active_interaction_id) if request.active_interaction_id else None
            ),
            "form_state": ctx["form_state"],
        }
    )

    final_messages = result["messages"]
    reply_text = ""
    tool_calls_used = []
    for m in reversed(final_messages):
        if isinstance(m, AIMessage) and m.content:
            reply_text = m.content
            break
    for m in final_messages:
        if isinstance(m, AIMessage) and getattr(m, "tool_calls", None):
            tool_calls_used.extend([tc["name"] for tc in m.tool_calls])

    crud.save_chat_message(db, request.session_id, "user", request.message)
    crud.save_chat_message(db, request.session_id, "assistant", reply_text)

    return schemas.ChatResponse(
        session_id=request.session_id,
        reply=reply_text,
        tool_calls=tool_calls_used,
        updated_form=ctx["form_state"],
    )
