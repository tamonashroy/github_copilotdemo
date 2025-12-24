"""FastAPI application entrypoint."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from src.app.core.config import settings
from src.app.core.logging import configure_logging
from src.app.api.v1 import materials as materials_router
from src.app.db.seed import seed_data

configure_logging()
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    app = FastAPI(title='Materials API', version='1.0.0')
    # Minimal CORS for local development only
    if settings.app_env == 'development':
        app.add_middleware(
            CORSMiddleware,
            allow_origins=['http://localhost', 'http://127.0.0.1'],
            allow_credentials=True,
            allow_methods=['GET'],
            allow_headers=['*'],
        )

    app.include_router(materials_router.router, prefix='/api/v1')

    @app.on_event('startup')
    def on_startup() -> None:
        logger.info('Starting application; running DB seed if needed')
        try:
            seed_data()
        except Exception as exc:  # pragma: no cover - surface errors handled in seed
            logger.exception('Failed to seed data: %s', exc)

    return app


app = create_app()
