"""Pytest fixtures for the application tests."""
from __future__ import annotations

import os
import tempfile

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.app.db.base import Base
from src.app.db.session import get_db


@pytest.fixture(scope='session')
def temp_db_path(tmp_path_factory: pytest.TempPathFactory) -> str:
    path = tmp_path_factory.mktemp('data') / 'test_materials.db'
    return str(path)


@pytest.fixture(scope='session')
def test_app(temp_db_path: str):
    # configure a temporary sqlite file for tests
    db_url = f'sqlite:///{temp_db_path}'
    engine = create_engine(db_url, connect_args={"check_same_thread": False}, future=True)
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

    # create tables
    Base.metadata.create_all(bind=engine)

    # seed minimal test data (reads project data file if available)
    try:
        import csv
        from pathlib import Path

        seed_file = Path('data') / 'materials_seed.csv'
        if seed_file.exists():
            with open(seed_file, 'r', encoding='utf-8') as fh:
                reader = csv.DictReader(fh)
                db = TestingSessionLocal()
                for row in reader:
                    from src.app.models.material import Material

                    db.merge(
                        Material(
                            material_number=row['material_number'].strip(),
                            name=row['name'].strip(),
                            region=row['region'].strip(),
                        )
                    )
                db.commit()
                db.close()
    except Exception:
        # non-fatal for tests
        pass

    # ensure the application config will use the test database by setting env before import
    import os

    os.environ['DATABASE_URL'] = db_url

    from src.app.main import create_app

    app = create_app()

    def _get_test_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    # override the dependency properly with the function object
    app.dependency_overrides[get_db] = _get_test_db

    client = TestClient(app)
    yield client
