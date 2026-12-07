from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_enter_session_action_definition import (
    EnvironmentEnterSessionActionDefinition,
    EnvironmentEnterSessionActionDefinitionDict,
)
from .environment_exit_session_action_definition import (
    EnvironmentExitSessionActionDefinition,
    EnvironmentExitSessionActionDefinitionDict,
)
from .sync_input_job_attachments_session_action_definition import (
    SyncInputJobAttachmentsSessionActionDefinition,
    SyncInputJobAttachmentsSessionActionDefinitionDict,
)
from .task_run_session_action_definition import TaskRunSessionActionDefinition, TaskRunSessionActionDefinitionDict


class SessionActionDefinition(SdkBaseModel):
    """Exactly one member is set."""

    env_enter: Optional[EnvironmentEnterSessionActionDefinition] = Field(default=UNSET, alias="envEnter")
    env_exit: Optional[EnvironmentExitSessionActionDefinition] = Field(default=UNSET, alias="envExit")
    task_run: Optional[TaskRunSessionActionDefinition] = Field(default=UNSET, alias="taskRun")
    sync_input_job_attachments: Optional[SyncInputJobAttachmentsSessionActionDefinition] = Field(
        default=UNSET, alias="syncInputJobAttachments"
    )


class SessionActionDefinitionDict(TypedDict):
    env_enter: NotRequired[EnvironmentEnterSessionActionDefinitionDict]
    env_exit: NotRequired[EnvironmentExitSessionActionDefinitionDict]
    task_run: NotRequired[TaskRunSessionActionDefinitionDict]
    sync_input_job_attachments: NotRequired[SyncInputJobAttachmentsSessionActionDefinitionDict]
