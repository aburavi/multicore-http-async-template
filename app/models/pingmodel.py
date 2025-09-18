from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional

class ModelPing(BaseModel):
    createdat : Optional[datetime]
    ping : Optional[bool]
    body : Optional[List[str]]
    pong : Optional[bool]
    