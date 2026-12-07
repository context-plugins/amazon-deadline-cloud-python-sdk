from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_status_session_summary import LifecycleStatusSessionSummaryOrStr
from .enums.target_lifecycle_status_session_summary import TargetLifecycleStatusSessionSummaryOrStr


class SessionSummary(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The session ID."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""

    worker_id: str = Field(alias="workerId")
    """The worker ID."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The date and time the resource started running."""

    lifecycle_status: LifecycleStatusSessionSummaryOrStr = Field(alias="lifecycleStatus")
    """The life cycle status for the session."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    target_lifecycle_status: Optional[TargetLifecycleStatusSessionSummaryOrStr] = Field(
        default=UNSET, alias="targetLifecycleStatus"
    )
    """The target life cycle status for the session."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class SessionSummaryDict(TypedDict):
    session_id: str
    fleet_id: str
    worker_id: str
    started_at: RFC3339DateTime
    lifecycle_status: LifecycleStatusSessionSummaryOrStr
    ended_at: NotRequired[RFC3339DateTime]
    target_lifecycle_status: NotRequired[TargetLifecycleStatusSessionSummaryOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
