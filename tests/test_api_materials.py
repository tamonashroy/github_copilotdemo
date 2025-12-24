"""API tests for materials endpoints."""
from __future__ import annotations

def test_list_materials(test_app):
    client = test_app
    r = client.get('/api/v1/materials')
    assert r.status_code == 200
    data = r.json()
    assert 'total_count' in data and 'items' in data


def test_get_material_not_found(test_app):
    client = test_app
    r = client.get('/api/v1/materials/NOPE')
    assert r.status_code == 404
