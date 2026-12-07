from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .acquired_limit import AcquiredLimit, AcquiredLimitDict
from .enums.status_aws_deadline_cloud_operations_api import StatusAwsDeadlineCloudOperationsApiOrStr
from .session_action_definition import SessionActionDefinition, SessionActionDefinitionDict
from .task_run_manifest_properties_response import (
    TaskRunManifestPropertiesResponse,
    TaskRunManifestPropertiesResponseDict,
)


class GetSessionActionResponse(SdkBaseModel):
    session_action_id: str = Field(alias="sessionActionId")
    """The session action ID."""

    status: StatusAwsDeadlineCloudOperationsApiOrStr
    """The status of the session action."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    worker_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="workerUpdatedAt")
    """The Linux timestamp of the date and time the session action was last updated."""

    progress_percent: Optional[float] = Field(default=UNSET, alias="progressPercent")
    """The percentage completed for a session action."""

    manifests: Optional[list[TaskRunManifestPropertiesResponse]] = UNSET
    """The list of manifest properties that describe file attachments for the task run."""

    session_id: str = Field(alias="sessionId")
    """The session ID for the session action."""

    process_exit_code: Optional[int] = Field(default=UNSET, alias="processExitCode")
    """The process exit code. The default Deadline Cloud worker agent converts unsigned 32-bit exit codes to signed
    32-bit exit codes."""

    progress_message: Optional[str] = Field(default=UNSET, alias="progressMessage")
    """The message that communicates the progress of the session action."""

    acquired_limits: Optional[list[AcquiredLimit]] = Field(default=UNSET, alias="acquiredLimits")
    """The limits and their amounts acquired during a session action. If no limits were acquired during the session,
    this field isn't returned."""

    definition: SessionActionDefinition
    """Exactly one member is set."""


class GetSessionActionResponseDict(TypedDict):
    session_action_id: str
    status: StatusAwsDeadlineCloudOperationsApiOrStr
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    worker_updated_at: NotRequired[RFC3339DateTime]
    progress_percent: NotRequired[float]
    manifests: NotRequired[list[TaskRunManifestPropertiesResponseDict]]
    session_id: str
    process_exit_code: NotRequired[int]
    progress_message: NotRequired[str]
    acquired_limits: NotRequired[list[AcquiredLimitDict]]
    definition: SessionActionDefinitionDict
