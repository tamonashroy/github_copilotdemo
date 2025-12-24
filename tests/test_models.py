"""Model tests for basic ORM behavior."""
from __future__ import annotations

from src.app.models.material import Material


def test_material_repr():
    mat = Material(material_number='X1', name='Test', region='APAC')
    r = repr(mat)
    assert 'X1' in r
