from array import array
import asyncio
from functools import reduce
import io
from multiprocessing.dummy import Array
import os
from datetime import datetime, date

from typing import Any, Dict, Union
from sqlalchemy.sql.functions import user

from structlog.types import FilteringBoundLogger

import json
from collections import OrderedDict

from app.repositories.ping import PingRepository
from app.modules.utils import convert_to_basic_filter

from app.models import (
    ModelPing
)

class PingService:
    def __init__(self, repo: PingRepository, logger: FilteringBoundLogger) -> None:
        self.repo: PingRepository = repo
        self.logger: FilteringBoundLogger = logger

    async def reset_database(self):
        await self.repo.resetDB()
        return {"status": "00", "remark": "database reset"}

#Ping
    async def new_ping(self, request: ModelPing) -> Dict[str, Any]:
        # self.logger.info("request new userapp : " + str(request))
        result, msgid, remark = await self.repo.new_ping(request)
        if result is None:
            return {"status": msgid, "remark": remark, "data": None}
        else:
            return {"status": "00", "remark": remark, "data": result}

    async def update_ping(self, request: ModelPing, db_id: str = None):
        result, msgid, remark = await self.repo.update_users(request, db_id)
        if msgid == '00':
            return {"status": "00", "remark": remark, "data": result}
        else:
            return {"status": msgid, "remark": remark, "data": None}
    
    async def get_ping_by_id(self, id: str) -> Dict[str, Any]:
        result, remark = await self.repo.get_users_by_db_id(id)
        if result:
            return {"status": "00", "remark": remark, "data": result.EntityUser}
        else:
            return {"status": "00", "remark": remark, "data": None}

    async def get_all_ping(self, 
        order_by: str, keyword: str, order_type: str, 
        limit: int, offset: int, 
        rolecode: str = None) -> Dict[str, Any]:
        
        basic_filter = convert_to_basic_filter(rolecode=rolecode)
        result, remark = await self.repo.get_all_profile(order_by, keyword, order_type, limit, offset, basic_filter)
        if (result or remark == 'Success'):
            return {"status": "00", "remark": remark, "data": result}
        else:
            return {"status": "02", "remark": remark, "data": None}
                      
