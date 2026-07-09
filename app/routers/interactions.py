"""
CRUD endpoints for logged interactions. Backs the left-panel form:
create on submit, list for history, patch for edits triggered either
manually or by the AI assistant's "Edit Interaction" tool.
"""
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/api/interactions", tags=["Interactions"])


@router.get("/", response_model=list[schemas.InteractionOut])
def list_interactions(hcp_id: Optional[UUID] = Query(None), db: Session = Depends(get_db)):
    return crud.list_interactions(db, hcp_id=hcp_id)


@router.get("/{interaction_id}", response_model=schemas.InteractionOut)
def get_interaction(interaction_id: UUID, db: Session = Depends(get_db)):
    interaction = crud.get_interaction(db, interaction_id)
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction


@router.post("/", response_model=schemas.InteractionOut, status_code=201)
def create_interaction(data: schemas.InteractionCreate, db: Session = Depends(get_db)):
    return crud.create_interaction(db, data)


@router.patch("/{interaction_id}", response_model=schemas.InteractionOut)
def update_interaction(interaction_id: UUID, data: schemas.InteractionUpdate, db: Session = Depends(get_db)):
    interaction = crud.update_interaction(db, interaction_id, data)
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction


@router.delete("/{interaction_id}", status_code=204)
def delete_interaction(interaction_id: UUID, db: Session = Depends(get_db)):
    ok = crud.delete_interaction(db, interaction_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Interaction not found")
