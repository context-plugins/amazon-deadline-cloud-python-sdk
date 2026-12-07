from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assigned_session import AssignedSession, AssignedSessionDict
from .enums.desired_worker_status import DesiredWorkerStatusOrStr


class UpdateWorkerScheduleResponse(SdkBaseModel):
    assigned_sessions: dict[str, AssignedSession] = Field(alias="assignedSessions")
    """The assigned sessions to update."""

    cancel_session_actions: dict[str, Any] = Field(alias="cancelSessionActions")
    """The session actions associated with the worker schedule to cancel."""

    desired_worker_status: Optional[DesiredWorkerStatusOrStr] = Field(default=UNSET, alias="desiredWorkerStatus")
    """The status to update the worker to."""

    update_interval_seconds: int = Field(alias="updateIntervalSeconds")
    """Updates the time interval (in seconds) for the schedule."""


class UpdateWorkerScheduleResponseDict(TypedDict):
    assigned_sessions: dict[str, AssignedSessionDict]
    cancel_session_actions: dict[str, Any]
    desired_worker_status: NotRequired[DesiredWorkerStatusOrStr]
    update_interval_seconds: int
