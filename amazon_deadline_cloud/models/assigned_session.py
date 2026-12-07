from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assigned_session_action import AssignedSessionAction, AssignedSessionActionDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class AssignedSession(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The queue ID of the assigned session."""

    job_id: str = Field(alias="jobId")
    """The job ID for the assigned session."""

    session_actions: list[AssignedSessionAction] = Field(alias="sessionActions")
    """The session actions to apply to the assigned session."""

    log_configuration: LogConfiguration = Field(alias="logConfiguration")
    metadata: Optional[dict[str, str]] = UNSET
    """Key-value hints that the service provides to guide how the session runs. This value is used by the worker
    agent."""


class AssignedSessionDict(TypedDict):
    queue_id: str
    job_id: str
    session_actions: list[AssignedSessionActionDict]
    log_configuration: LogConfigurationDict
    metadata: NotRequired[dict[str, str]]
