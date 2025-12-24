"""Business logic for reading materials from the database."""
from __future__ import annotations

from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, asc, desc, func

from src.app.models.material import Material


def _apply_sort(query, sort_by: Optional[str]):
    if not sort_by:
        return query.order_by(asc(Material.material_number))
    if sort_by == 'name':
        return query.order_by(asc(Material.name))
    if sort_by == '-name':
        return query.order_by(desc(Material.name))
    if sort_by == '-material_number':
        return query.order_by(desc(Material.material_number))
    return query.order_by(asc(Material.material_number))


def list_materials(
    db: Session,
    limit: int = 25,
    offset: int = 0,
    region: Optional[str] = None,
    sort_by: Optional[str] = None,
) -> Tuple[int, List[Material]]:
    """Return total count and list of materials with pagination and optional filtering."""
    base = select(Material)
    if region:
        base = base.where(Material.region == region)

    # compute total count
    count_q = select(func.count()).select_from(Material)
    if region:
        count_q = count_q.where(Material.region == region)
    total_count = int(db.execute(count_q).scalar_one())

    query = base
    query = _apply_sort(query, sort_by)
    query = query.limit(limit).offset(offset)
    results = db.execute(query).scalars().all()
    return total_count, results


def get_material(db: Session, material_number: str) -> Optional[Material]:
    """Fetch one material by primary key."""
    return db.get(Material, material_number)
