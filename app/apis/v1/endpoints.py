from asyncio.log import logger
from cmath import log
import uuid
from typing import Dict, List, Optional
from urllib import request
from xmlrpc.client import boolean

from sqlalchemy.sql.sqltypes import JSON
from fastapi import FastAPI, status, Header, APIRouter, Depends, HTTPException, File, UploadFile, Request
from starlette.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime

from aiohttp import ClientSession, ClientTimeout
from starlette.requests import Request

from app.services.ping import PingService
from app.models import (
    ModelPing
)

import io
import os
import logging
from datetime import date
from pydantic import BaseModel, Json
logging.basicConfig(level=logging.DEBUG)
        
class Api(FastAPI):
    def __init__(self, svc: PingService, debug: bool = False, title: str = "API-Sample", description: str = "", version: str = "0.1.0", openapi_url: str = "/api/v1/api.json", docs_url="/docs", servers: List[Dict[str, str]] = None) -> None:
        super().__init__(debug=debug, title=title, description=description, version=version, openapi_url=openapi_url, docs_url=docs_url, servers=servers)
        self.svc: PingService = svc
        hello = APIRouter(prefix="/api/v1/hello")
        health = APIRouter(prefix="/api/v1/health")
        ping = APIRouter(prefix="/api/v1/ping")

        self.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

        @self.on_event("startup")
        async def startup():
            timeout = ClientTimeout(10)
            self.svc.client = ClientSession(timeout=timeout)
            await self.svc.repo.init_db()
            
        @hello.post("/", dependencies=[], 
                    summary="Hello : Send Hello",
                    status_code=status.HTTP_200_OK,
                    tags=["hello"])
        async def send_hello(name: str = "World"):
            return {"message": f"Hello, {name}!"}
            
        self.include_router(hello)

        @health.get("/", dependencies=[], 
                    summary="Hello : Send Health",
                    status_code=status.HTTP_200_OK,
                    tags=["health"])
        async def send_health():
            return {"status": "OK", "message": "Service is healthy"}
            
        self.include_router(health)
        
        @ping.post("", dependencies=[],
                       summary="Ping : Pinging",
                       status_code=status.HTTP_201_CREATED,
                       tags=["pings"])
        async def new_ping(request: ModelPing):
            result = await self.svc.new_ping(request)
            if result["status"] == "00":
                return JSONResponse(result, status_code=status.HTTP_200_OK)
            else:
                return JSONResponse(result, status_code=status.HTTP_400_BAD_REQUEST)
            
        @ping.put("", dependencies=[],
                      summary="Ping : Update Ping",
                      status_code=status.HTTP_201_CREATED,
                      tags=["pings"])
        async def update_users(request: ModelPing, db_id: str = None):
             result = await self.svc.update_ping(request, db_id=db_id)
             if result["status"] == "00":
                 return JSONResponse(result, status_code=status.HTTP_200_OK)
             else:
                 return JSONResponse(result, status_code=status.HTTP_400_BAD_REQUEST)

        @ping.get("/id/{db_id}", dependencies=[], 
                      summary="Ping : Detail Data ping by id",
                     status_code=status.HTTP_200_OK,
                     tags=["pings"])
        async def get_ping_by_id(db_id: str):
            result = await self.svc.get_ping_by_id(db_id)
            if result["status"] == "00":
                return result
            else:
                return JSONResponse(result, status_code=status.HTTP_400_BAD_REQUEST)

        @ping.get("/all", dependencies=[],
                      summary="Ping : List All Data Ping",
                     status_code=status.HTTP_200_OK,
                     tags=["pings"])
        async def get_all_ping(    
                                    order_by: Optional[str]=None,
                                    keyword: Optional[str]=None,
                                    order_type: Optional[str]='ASC',
                                    limit: Optional[int]=10,
                                    page: Optional[int]=1):
            offset = (page - 1) * limit

            result = await self.svc.get_all_ping(order_by, keyword, order_type, limit, offset)
            if result["status"] == "00":
                return result
            else:
                return JSONResponse(result, status_code=status.HTTP_400_BAD_REQUEST)
        
        self.include_router(ping)

