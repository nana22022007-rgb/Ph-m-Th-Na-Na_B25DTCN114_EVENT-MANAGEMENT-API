from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class EventTaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "todo"  # todo, in_progress, done
    due_date: Optional[datetime] = None
    assigned_to: Optional[int] = None  # user_id của người được giao task

class EventTaskCreate(EventTaskBase):
    event_id: int

class EventTaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[datetime] = None
    assigned_to: Optional[int] = None

class EventTaskResponse(EventTaskBase):
    id: int
    event_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)