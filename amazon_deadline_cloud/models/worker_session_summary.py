from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_status_worker_session_summary import LifecycleStatusWorkerSessionSummaryOrStr
from .enums.target_lifecycle_status_worker_session_summary import TargetLifecycleStatusWorkerSessionSummaryOrStr


class WorkerSessionSummary(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The session ID for the session action."""

    queue_id: str = Field(alias="queueId")
    """The queue ID for the queue associated to the worker."""

    job_id: str = Field(alias="jobId")
    """The job ID for the job associated with the worker's session."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The date and time the resource started running."""

    lifecycle_status: LifecycleStatusWorkerSessionSummaryOrStr = Field(alias="lifecycleStatus")
    """The life cycle status for the worker's session."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    target_lifecycle_status: Optional[TargetLifecycleStatusWorkerSessionSummaryOrStr] = Field(
        default=UNSET, alias="targetLifecycleStatus"
    )
    """The life cycle status"""


class WorkerSessionSummaryDict(TypedDict):
    session_id: str
    queue_id: str
    job_id: str
    started_at: RFC3339DateTime
    lifecycle_status: LifecycleStatusWorkerSessionSummaryOrStr
    ended_at: NotRequired[RFC3339DateTime]
    target_lifecycle_status: NotRequired[TargetLifecycleStatusWorkerSessionSummaryOrStr]
