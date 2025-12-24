"""Seeding logic to populate the database from CSV on first run."""
from __future__ import annotations

import csv
import os
from typing import List
from sqlalchemy import select

from src.app.core.config import settings
from src.app.db.session import SessionLocal, engine
from src.app.models.material import Material
from src.app.db.base import Base


def _read_seed_csv(path: str) -> List[dict]:
    with open(path, 'r', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        return [row for row in reader]


def seed_data() -> None:
    """Idempotent seed: create tables and populate from data/materials_seed.csv if empty."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing = db.execute(select(Material)).scalars().first()
        if existing:
            return

        seed_path = os.path.join(os.getcwd(), 'data', 'materials_seed.csv')
        if not os.path.exists(seed_path):
            return

        rows = _read_seed_csv(seed_path)
        for row in rows:
            mat = Material(
                material_number=row['material_number'].strip(),
                name=row['name'].strip(),
                region=row['region'].strip(),
            )
            db.merge(mat)
        db.commit()
    finally:
        db.close()
