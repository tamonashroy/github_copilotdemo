"""ORM model for materials."""
from __future__ import annotations

from sqlalchemy import Column, String, Index
from src.app.db.base import Base


class Material(Base):
    """Represents a material entity."""

    __tablename__ = 'materials'

    material_number = Column(String(32), primary_key=True, nullable=False)
    name = Column(String(255), nullable=False)
    region = Column(String(32), nullable=False, index=True)

    __table_args__ = (Index('ix_materials_material_number', 'material_number'),)

    def __repr__(self) -> str:  # pragma: no cover - convenience repr
        return f"Material({self.material_number!r}, {self.name!r}, {self.region!r})"
