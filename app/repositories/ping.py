from array import array
import uuid
from typing import List, Tuple, Union
from datetime import datetime

from sqlalchemy.sql.functions import user, now

import gevent
from sqlalchemy import update, delete, desc, and_
from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine
from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker, subqueryload, joinedload
from structlog.types import FilteringBoundLogger

from app.entities import (
    Base,
    EntityPing
)

from app.models import (
    ModelPing
)

from app.modules.utils import new_object, update_object, get_object_by_id, get_all_object

class PingRepository:
    def __init__(self, engine: AsyncEngine, logger: FilteringBoundLogger) -> None:
        self.engine = engine
        self.logger = logger
        self.asyncSession = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

    async def init_db(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def reset_db(self):
        print('prepare reset DB')
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)

    async def new_ping(self, request: ModelPing) -> Tuple[Union[None, EntityPing], str, str]:
        #--
        new_ping = EntityPing(
            ping=request.ping,
            body=request.body,
            pong=request.pong,
        )
        return await new_object(self, new_ping, request)

    async def update_ping(self, request: ModelPing, db_id: str = None) -> Tuple[Union[None, EntityPing], str, str]:
        """
        Update record
        @rtype: object
        """
        query_stmt = select(EntityPing).where(
            EntityPing.db_id == db_id
        )

        update_query_ping = (
            update(EntityPing)
                .where(EntityPing.db_id == db_id)
                .values(
                    ping=request.ping,
                    body=request.body,
                    pong=request.pong,
            )
        )

        return await update_object(self, query_stmt, update_query_ping, request)
        
    async def get_ping_by_db_id(self, db_id: str) -> Tuple[Union[None, EntityPing], str]:
        query_stmt = select(EntityPing).where(
            EntityPing.db_id == db_id
        )
        return await get_object_by_id(self, query_stmt, db_id)

    async def delete_ping_by_db_id(self, db_id: str = None) -> Tuple[Union[None, EntityPing], str, str]:
        """
        Update record
        @rtype: object
        """
        query_stmt = select(EntityPing).where(
            EntityPing.db_id == db_id
        )

        delete_query_ping = (
            update(EntityPing)
                .where(EntityPing.db_id == db_id)
                .values(
                    isactive=False,
            )
        )

        return await update_object(self, query_stmt, delete_query_ping, '')

