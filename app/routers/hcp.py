"""
HCP (Healthcare Professional) endpoints.
Powers the "HCP Search" field in the left panel of the Log Interaction screen.
"""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/api/hcps", tags=["HCP"])


@router.get("/", response_model=list[schemas.HCPOut])
def list_hcps(db: Session = Depends(get_db)):
    return crud.list_hcps(db)


@router.get("/search", response_model=list[schemas.HCPOut])
def search_hcps(q: str = Query("", description="search text"), db: Session = Depends(get_db)):
    return crud.search_hcps(db, query=q)


@router.get("/{hcp_id}", response_model=schemas.HCPOut)
def get_hcp(hcp_id: UUID, db: Session = Depends(get_db)):
    hcp = crud.get_hcp(db, hcp_id)
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    return hcp


@router.post("/", response_model=schemas.HCPOut, status_code=201)
def create_hcp(hcp: schemas.HCPCreate, db: Session = Depends(get_db)):
    return crud.create_hcp(db, hcp)
