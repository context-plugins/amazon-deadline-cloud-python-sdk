from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assigned_environment_enter_session_action_definition import (
    AssignedEnvironmentEnterSessionActionDefinition,
    AssignedEnvironmentEnterSessionActionDefinitionDict,
)
from .assigned_environment_exit_session_action_definition import (
    AssignedEnvironmentExitSessionActionDefinition,
    AssignedEnvironmentExitSessionActionDefinitionDict,
)
from .assigned_sync_input_job_attachments_session_action_definition import (
    AssignedSyncInputJobAttachmentsSessionActionDefinition,
    AssignedSyncInputJobAttachmentsSessionActionDefinitionDict,
)
from .assigned_task_run_session_action_definition import (
    AssignedTaskRunSessionActionDefinition,
    AssignedTaskRunSessionActionDefinitionDict,
)


class AssignedSessionActionDefinition(SdkBaseModel):
    """Exactly one member is set."""

    env_enter: Optional[AssignedEnvironmentEnterSessionActionDefinition] = Field(default=UNSET, alias="envEnter")
    env_exit: Optional[AssignedEnvironmentExitSessionActionDefinition] = Field(default=UNSET, alias="envExit")
    task_run: Optional[AssignedTaskRunSessionActionDefinition] = Field(default=UNSET, alias="taskRun")
    sync_input_job_attachments: Optional[AssignedSyncInputJobAttachmentsSessionActionDefinition] = Field(
        default=UNSET, alias="syncInputJobAttachments"
    )


class AssignedSessionActionDefinitionDict(TypedDict):
    env_enter: NotRequired[AssignedEnvironmentEnterSessionActionDefinitionDict]
    env_exit: NotRequired[AssignedEnvironmentExitSessionActionDefinitionDict]
    task_run: NotRequired[AssignedTaskRunSessionActionDefinitionDict]
    sync_input_job_attachments: NotRequired[AssignedSyncInputJobAttachmentsSessionActionDefinitionDict]
