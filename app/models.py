"""
ORM models.

HCP              - Healthcare Professional master record.
Interaction      - A single logged interaction with an HCP (visit/call/email...).
ChatMessage      - Persisted turn of the AI Assistant chat, per session, so the
                   conversation can be replayed / audited.
"""
import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Text, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class HCP(Base):
    __tablename__ = "hcps"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, index=True)
    specialty = Column(String, nullable=True)
    hospital = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    location = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    interactions = relationship(
        "Interaction", back_populates="hcp", cascade="all, delete-orphan"
    )


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    hcp_id = Column(UUID(as_uuid=True), ForeignKey("hcps.id"), nullable=False)

    interaction_type = Column(String, default="Visit")  # Visit, Call, Email, Conference
    interaction_datetime = Column(DateTime, default=datetime.utcnow)
    attendees = Column(JSON, default=list)              # ["Dr. Smith", "Rep John"]
    topics_discussed = Column(Text, default="")
    voice_note_summary = Column(Text, default="")
    materials_shared = Column(JSON, default=list)        # ["Brochure A", "Clinical study PDF"]
    samples_distributed = Column(JSON, default=list)     # [{"name": "DrugX", "qty": 10}]
    sentiment = Column(String, default="neutral")        # positive | neutral | negative
    outcomes = Column(Text, default="")
    follow_up_actions = Column(JSON, default=list)        # [{"task": "...", "due_date": "..."}]

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    hcp = relationship("HCP", back_populates="interactions")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(String, index=True, nullable=False)
    role = Column(String, nullable=False)  # user | assistant
    content = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
