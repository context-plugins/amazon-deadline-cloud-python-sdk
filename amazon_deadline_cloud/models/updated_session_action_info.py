from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.completed_status import CompletedStatusOrStr
from .task_run_manifest_properties_request import TaskRunManifestPropertiesRequest, TaskRunManifestPropertiesRequestDict


class UpdatedSessionActionInfo(SdkBaseModel):
    completed_status: Optional[CompletedStatusOrStr] = Field(default=UNSET, alias="completedStatus")
    """The status of the session upon completion."""

    process_exit_code: Optional[int] = Field(default=UNSET, alias="processExitCode")
    """The process exit code. The default Deadline Cloud worker agent converts unsigned 32-bit exit codes to signed
    32-bit exit codes."""

    progress_message: Optional[str] = Field(default=UNSET, alias="progressMessage")
    """A message to indicate the progress of the updated session action."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The updated time."""

    progress_percent: Optional[float] = Field(default=UNSET, alias="progressPercent")
    """The percentage completed."""

    manifests: Optional[list[TaskRunManifestPropertiesRequest]] = UNSET
    """A list of output manifest properties reported by the worker agent, with each entry corresponding to a manifest
    property in the job."""


class UpdatedSessionActionInfoDict(TypedDict):
    completed_status: NotRequired[CompletedStatusOrStr]
    process_exit_code: NotRequired[int]
    progress_message: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    progress_percent: NotRequired[float]
    manifests: NotRequired[list[TaskRunManifestPropertiesRequestDict]]
