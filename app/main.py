import os
import structlog
from sqlalchemy.ext.asyncio import create_async_engine

from app.repositories import PingRepository
from app.services.ping import PingService
from app.config import settings
from app.apis.v1.endpoints import Api

POSTGRES_DB_URI = f"postgresql+asyncpg://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_SERVER}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DATABASE}"

dbengine = create_async_engine(
    POSTGRES_DB_URI,
    echo=False,  # set it to True if you wanna know what sqlalchemy did
    pool_size=100,
    max_overflow=200,
    pool_recycle=300,
    pool_pre_ping=True,
    pool_use_lifo=True,
)
logger = structlog.get_logger("sample-app")

apirepo = PingRepository(dbengine, logger)
apisvc = PingService(apirepo, logger)
api = Api(apisvc)