"""API router for materials endpoints."""
from __future__ import annotations

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from src.app.db.session import get_db
from src.app.schemas.material import MaterialOut, MaterialListResponse, REGIONS
from src.app.services.materials_service import list_materials, get_material

router = APIRouter(tags=['materials'])


@router.get('/materials', response_model=MaterialListResponse)
def read_materials(
    limit: int = Query(25, ge=1, le=100),
    offset: int = Query(0, ge=0),
    region: Optional[str] = Query(None),
    sort_by: Optional[str] = Query(None, description='Sort by material_number or name, prefix with - for desc'),
    db: Session = Depends(get_db),
) -> MaterialListResponse:
    """List materials with optional region filter, pagination and sorting."""
    if region and region not in REGIONS:
        raise HTTPException(status_code=400, detail=f'Invalid region: {region}')
    total, items = list_materials(db=db, limit=limit, offset=offset, region=region, sort_by=sort_by)
    return MaterialListResponse(total_count=total, items=[MaterialOut.model_validate(m) for m in items])


@router.get('/materials/{material_number}', response_model=MaterialOut)
def read_material(material_number: str, db: Session = Depends(get_db)) -> MaterialOut:
    """Fetch a single material by material_number."""
    material = get_material(db, material_number)
    if material is None:
        raise HTTPException(status_code=404, detail='Material not found')
    return MaterialOut.model_validate(material)


@router.get('/materials/by-region/{region}', response_model=MaterialListResponse)
def read_by_region(
    region: str, limit: int = Query(25, ge=1, le=100), offset: int = Query(0, ge=0), db: Session = Depends(get_db)
) -> MaterialListResponse:
    """List materials by region with pagination."""
    if region not in REGIONS:
        raise HTTPException(status_code=400, detail=f'Invalid region: {region}')
    total, items = list_materials(db=db, limit=limit, offset=offset, region=region)
    return MaterialListResponse(total_count=total, items=[MaterialOut.model_validate(m) for m in items])
