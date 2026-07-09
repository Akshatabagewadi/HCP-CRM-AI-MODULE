"""
Plain data-access functions (no FastAPI / HTTP concerns here).
Both the REST routers and the LangGraph agent tools call into this module,
so business logic for "how to search an HCP" or "how to save an interaction"
lives in exactly one place.
"""
from uuid import UUID
from typing import Optional, List

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app import models, schemas


# ---------- HCP ----------
def create_hcp(db: Session, hcp: schemas.HCPCreate) -> models.HCP:
    db_hcp = models.HCP(**hcp.model_dump())
    db.add(db_hcp)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp


def get_hcp(db: Session, hcp_id: UUID) -> Optional[models.HCP]:
    return db.query(models.HCP).filter(models.HCP.id == hcp_id).first()


def search_hcps(db: Session, query: str = "", limit: int = 10) -> List[models.HCP]:
    q = db.query(models.HCP)
    if query:
        like = f"%{query}%"
        q = q.filter(
            or_(
                models.HCP.name.ilike(like),
                models.HCP.specialty.ilike(like),
                models.HCP.hospital.ilike(like),
            )
        )
    return q.order_by(models.HCP.name).limit(limit).all()


def list_hcps(db: Session) -> List[models.HCP]:
    return db.query(models.HCP).order_by(models.HCP.name).all()


# ---------- Interaction ----------
def create_interaction(db: Session, data: schemas.InteractionCreate) -> models.Interaction:
    payload = data.model_dump()
    db_interaction = models.Interaction(**payload)
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction


def get_interaction(db: Session, interaction_id: UUID) -> Optional[models.Interaction]:
    return db.query(models.Interaction).filter(models.Interaction.id == interaction_id).first()


def list_interactions(db: Session, hcp_id: Optional[UUID] = None) -> List[models.Interaction]:
    q = db.query(models.Interaction)
    if hcp_id:
        q = q.filter(models.Interaction.hcp_id == hcp_id)
    return q.order_by(models.Interaction.interaction_datetime.desc()).all()


def update_interaction(
    db: Session, interaction_id: UUID, data: schemas.InteractionUpdate
) -> Optional[models.Interaction]:
    db_interaction = get_interaction(db, interaction_id)
    if not db_interaction:
        return None
    updates = data.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(db_interaction, key, value)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction


def delete_interaction(db: Session, interaction_id: UUID) -> bool:
    db_interaction = get_interaction(db, interaction_id)
    if not db_interaction:
        return False
    db.delete(db_interaction)
    db.commit()
    return True


# ---------- Chat ----------
def save_chat_message(db: Session, session_id: str, role: str, content: str) -> models.ChatMessage:
    msg = models.ChatMessage(session_id=session_id, role=role, content=content)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_chat_history(db: Session, session_id: str, limit: int = 20) -> List[models.ChatMessage]:
    return (
        db.query(models.ChatMessage)
        .filter(models.ChatMessage.session_id == session_id)
        .order_by(models.ChatMessage.created_at.asc())
        .limit(limit)
        .all()
    )
