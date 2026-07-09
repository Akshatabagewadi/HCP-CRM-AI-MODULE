"""
Tool definitions for the LangGraph agent.

Each tool is created by `build_tools(db, ctx)` so it closes over:
  - `db`  : the request-scoped SQLAlchemy session (real DB persistence)
  - `ctx` : a mutable dict the tools write into (`ctx["form_state"]`) so the
            FastAPI layer can return the updated form back to the frontend
            after the graph finishes running.

Tools implemented (per requirements):
  1. search_hcp        - fuzzy search the HCP master table
  2. log_interaction   - create a new interaction record
  3. edit_interaction  - patch an existing interaction record
  4. generate_summary  - summarize free text (e.g. a voice note transcript)
  5. suggest_follow_up - recommend follow-up tasks from interaction context
"""
import json
from typing import Any, List, Optional
from uuid import UUID

from langchain_core.tools import tool
from sqlalchemy.orm import Session

from app import crud, schemas
from app.agent.llm import get_llm


def build_tools(db: Session, ctx: dict):

    @tool
    def search_hcp(query: str) -> str:
        """Search for a Healthcare Professional (HCP) by name, specialty or
        hospital. Returns a JSON list of matches with id, name, specialty,
        hospital. Use this before logging an interaction if you don't
        already know the hcp_id."""
        results = crud.search_hcps(db, query=query, limit=5)
        matches = [
            {
                "id": str(h.id),
                "name": h.name,
                "specialty": h.specialty,
                "hospital": h.hospital,
            }
            for h in results
        ]
        if len(matches) == 1:
            ctx["form_state"]["hcp_id"] = matches[0]["id"]
            ctx["form_state"]["hcp_name"] = matches[0]["name"]
        return json.dumps({"matches": matches})

    @tool
    def generate_summary(text: str) -> str:
        """Summarize a block of free text (e.g. a voice note transcript or
        a description of a meeting) into a concise 2-4 sentence summary
        suitable for the 'Voice Note Summary' field. Also detects the
        overall sentiment (positive, neutral, or negative)."""
        llm = get_llm(temperature=0.1)
        prompt = (
            "Summarize the following healthcare rep / doctor interaction "
            "notes into a concise 2-4 sentence professional summary. Then, "
            "on a new line, output 'SENTIMENT: positive|neutral|negative' "
            "based on the doctor's tone.\n\nTEXT:\n" + text
        )
        result = llm.invoke(prompt).content
        summary, sentiment = result, "neutral"
        if "SENTIMENT:" in result:
            parts = result.split("SENTIMENT:")
            summary = parts[0].strip()
            sentiment = parts[1].strip().lower()
            for s in ("positive", "neutral", "negative"):
                if s in sentiment:
                    sentiment = s
                    break
            else:
                sentiment = "neutral"
        ctx["form_state"]["voice_note_summary"] = summary
        ctx["form_state"]["sentiment"] = sentiment
        return json.dumps({"summary": summary, "sentiment": sentiment})

    @tool
    def suggest_follow_up(context: str) -> str:
        """Given the context of an interaction (topics discussed, outcomes,
        sentiment), recommend 1-3 concrete follow-up actions with a
        suggested due date. Returns a JSON list of {task, due_date}."""
        llm = get_llm(temperature=0.3)
        prompt = (
            "Based on this pharma/medical rep interaction context, suggest "
            "1 to 3 concrete, actionable follow-up tasks. Respond ONLY as a "
            "JSON array of objects with keys 'task' and 'due_date' "
            "(relative, e.g. 'in 1 week'). No prose, no markdown fences.\n\n"
            f"CONTEXT:\n{context}"
        )
        raw = llm.invoke(prompt).content.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        try:
            actions = json.loads(raw)
        except json.JSONDecodeError:
            actions = [{"task": raw, "due_date": "in 1 week"}]
        ctx["form_state"]["follow_up_actions"] = actions
        return json.dumps({"follow_up_actions": actions})

    @tool
    def log_interaction(
        hcp_id: Optional[str] = None,
        hcp_name: Optional[str] = None,
        interaction_type: str = "Visit",
        attendees: Optional[List[str]] = None,
        topics_discussed: str = "",
        voice_note_summary: str = "",
        materials_shared: Optional[List[str]] = None,
        samples_distributed: Optional[List[Any]] = None,
        sentiment: str = "neutral",
        outcomes: str = "",
        follow_up_actions: Optional[List[Any]] = None,
    ) -> str:
        """Create and persist a new interaction record in the database.
        If hcp_id is not known but hcp_name is provided, resolves it via
        search first. Returns the created interaction as JSON."""
        resolved_id = hcp_id or ctx["form_state"].get("hcp_id")
        if not resolved_id and hcp_name:
            matches = crud.search_hcps(db, query=hcp_name, limit=1)
            if matches:
                resolved_id = str(matches[0].id)
        if not resolved_id:
            return json.dumps({"error": "Could not resolve an HCP. Please search for the HCP first."})

        data = schemas.InteractionCreate(
            hcp_id=UUID(resolved_id),
            interaction_type=interaction_type,
            attendees=attendees or [],
            topics_discussed=topics_discussed,
            voice_note_summary=voice_note_summary,
            materials_shared=materials_shared or [],
            samples_distributed=samples_distributed or [],
            sentiment=sentiment,
            outcomes=outcomes,
            follow_up_actions=follow_up_actions or [],
        )
        interaction = crud.create_interaction(db, data)
        ctx["form_state"]["interaction_id"] = str(interaction.id)
        ctx["form_state"]["hcp_id"] = str(interaction.hcp_id)
        return json.dumps({"status": "created", "interaction_id": str(interaction.id)})

    @tool
    def edit_interaction(interaction_id: str, updates: dict) -> str:
        """Patch fields on an existing interaction record. `updates` is a
        dict whose keys are any of: interaction_type, attendees,
        topics_discussed, voice_note_summary, materials_shared,
        samples_distributed, sentiment, outcomes, follow_up_actions."""
        target_id = interaction_id or ctx["form_state"].get("interaction_id")
        if not target_id:
            return json.dumps({"error": "No interaction_id available to edit."})
        update_schema = schemas.InteractionUpdate(**updates)
        interaction = crud.update_interaction(db, UUID(target_id), update_schema)
        if not interaction:
            return json.dumps({"error": "Interaction not found."})
        ctx["form_state"].update(updates)
        return json.dumps({"status": "updated", "interaction_id": str(interaction.id)})

    return [
        search_hcp,
        log_interaction,
        edit_interaction,
        generate_summary,
        suggest_follow_up,
    ]
