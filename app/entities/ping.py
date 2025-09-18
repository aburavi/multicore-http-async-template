from sqlalchemy import (
    Column,
    String,
    Integer,
    Boolean,
    Date,
    DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.sql.sqltypes import ARRAY, Interval
from .db import Base

class EntityPing(Base):
    __tablename__ = "ping"
    db_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, index=True)
    ping = Column(Boolean, index=True)
    body = Column(String(100))
    pong = Column(Boolean)
    createdat = Column(DateTime, server_default=func.now())

    __mapper_args__ = {"eager_defaults": True}

    def to_dict(self):
        return {c.name: str(getattr(self, c.name)) if getattr(self, c.name) is not None else None for c in self.__table__.columns}
    