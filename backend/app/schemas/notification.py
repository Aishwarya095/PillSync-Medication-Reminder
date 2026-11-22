from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field


class NotificationTokenCreate(BaseModel):
    fcm_token: str = Field(..., min_length=1, example="fcm_sample_token_xyz_123")
    device_type: Optional[str] = Field("web", example="web")


class NotificationTokenResponse(BaseModel):
    id: int
    user_id: int
    fcm_token: str
    device_type: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class NotificationSendRequest(BaseModel):
    patient_id: Optional[int] = Field(None, description="Optional target patient ID for caregivers/admins")
    notification_type: str = Field(
        "Medicine Reminder",
        example="Medicine Reminder",
        description="One of: Medicine Reminder, Missed Dose, Snoozed Reminder, Schedule Update",
    )
    title: str = Field(..., example="Time for your Metformin")
    body: str = Field(..., example="Take 1 tablet (500mg) after food.")
    data: Optional[Dict[str, Any]] = Field(default_factory=dict)


class NotificationLogResponse(BaseModel):
    id: int
    user_id: int
    notification_type: str
    title: str
    body: str
    status: str
    sent_at: datetime

    class Config:
        from_attributes = True


class NotificationHistoryResponse(BaseModel):
    total_count: int
    notifications: List[NotificationLogResponse]
