"""
Pydantic schemas used for request validation and response serialization.
Kept separate from the ORM models so the API contract can evolve
independently of the DB schema.
"""
from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


# ---------- HCP ----------
class HCPBase(BaseModel):
    name: str
    specialty: Optional[str] = None
    hospital: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None


class HCPCreate(HCPBase):
    pass


class HCPOut(HCPBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    created_at: datetime


# ---------- Interaction ----------
class InteractionBase(BaseModel):
    hcp_id: UUID
    interaction_type: str = "Visit"
    interaction_datetime: Optional[datetime] = None
    attendees: List[str] = []
    topics_discussed: Optional[str] = ""
    voice_note_summary: Optional[str] = ""
    materials_shared: List[str] = []
    samples_distributed: List[Any] = []
    sentiment: str = "neutral"
    outcomes: Optional[str] = ""
    follow_up_actions: List[Any] = []


class InteractionCreate(InteractionBase):
    pass


class InteractionUpdate(BaseModel):
    interaction_type: Optional[str] = None
    interaction_datetime: Optional[datetime] = None
    attendees: Optional[List[str]] = None
    topics_discussed: Optional[str] = None
    voice_note_summary: Optional[str] = None
    materials_shared: Optional[List[str]] = None
    samples_distributed: Optional[List[Any]] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[List[Any]] = None


class InteractionOut(InteractionBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    created_at: datetime
    updated_at: datetime


# ---------- Chat ----------
class ChatRequest(BaseModel):
    session_id: str
    message: str
    # optional context so the agent knows which HCP/interaction is currently
    # loaded in the left panel form
    active_hcp_id: Optional[UUID] = None
    active_interaction_id: Optional[UUID] = None


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    tool_calls: List[str] = []
    updated_form: Optional[dict] = None
