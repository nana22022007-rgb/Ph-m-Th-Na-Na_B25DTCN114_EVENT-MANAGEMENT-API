from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class EventStaffBase(BaseModel):
    event_id: int
    user_id: int
    assigned_role: Optional[str] = "member"

class EventStaffCreate(EventStaffBase):
    pass


class EventStaffResponse(EventStaffBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)