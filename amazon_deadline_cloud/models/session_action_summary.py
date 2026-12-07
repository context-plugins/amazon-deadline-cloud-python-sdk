from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_deadline_cloud_operations_api import StatusAwsDeadlineCloudOperationsApiOrStr
from .session_action_definition_summary import SessionActionDefinitionSummary, SessionActionDefinitionSummaryDict
from .task_run_manifest_properties_response import (
    TaskRunManifestPropertiesResponse,
    TaskRunManifestPropertiesResponseDict,
)


class SessionActionSummary(SdkBaseModel):
    session_action_id: str = Field(alias="sessionActionId")
    """The session action ID."""

    status: StatusAwsDeadlineCloudOperationsApiOrStr
    """The status of the session action."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    worker_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="workerUpdatedAt")
    """The Linux timestamp of the last date and time that the session action was updated."""

    progress_percent: Optional[float] = Field(default=UNSET, alias="progressPercent")
    """The completion percentage for the session action."""

    manifests: Optional[list[TaskRunManifestPropertiesResponse]] = UNSET
    """The list of manifest properties that describe file attachments for the task run."""

    definition: SessionActionDefinitionSummary
    """Exactly one member is set."""


class SessionActionSummaryDict(TypedDict):
    session_action_id: str
    status: StatusAwsDeadlineCloudOperationsApiOrStr
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    worker_updated_at: NotRequired[RFC3339DateTime]
    progress_percent: NotRequired[float]
    manifests: NotRequired[list[TaskRunManifestPropertiesResponseDict]]
    definition: SessionActionDefinitionSummaryDict
