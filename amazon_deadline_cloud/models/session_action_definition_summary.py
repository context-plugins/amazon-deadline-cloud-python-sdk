from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_enter_session_action_definition_summary import (
    EnvironmentEnterSessionActionDefinitionSummary,
    EnvironmentEnterSessionActionDefinitionSummaryDict,
)
from .environment_exit_session_action_definition_summary import (
    EnvironmentExitSessionActionDefinitionSummary,
    EnvironmentExitSessionActionDefinitionSummaryDict,
)
from .sync_input_job_attachments_session_action_definition_summary import (
    SyncInputJobAttachmentsSessionActionDefinitionSummary,
    SyncInputJobAttachmentsSessionActionDefinitionSummaryDict,
)
from .task_run_session_action_definition_summary import (
    TaskRunSessionActionDefinitionSummary,
    TaskRunSessionActionDefinitionSummaryDict,
)


class SessionActionDefinitionSummary(SdkBaseModel):
    """Exactly one member is set."""

    env_enter: Optional[EnvironmentEnterSessionActionDefinitionSummary] = Field(default=UNSET, alias="envEnter")
    env_exit: Optional[EnvironmentExitSessionActionDefinitionSummary] = Field(default=UNSET, alias="envExit")
    task_run: Optional[TaskRunSessionActionDefinitionSummary] = Field(default=UNSET, alias="taskRun")
    sync_input_job_attachments: Optional[SyncInputJobAttachmentsSessionActionDefinitionSummary] = Field(
        default=UNSET, alias="syncInputJobAttachments"
    )


class SessionActionDefinitionSummaryDict(TypedDict):
    env_enter: NotRequired[EnvironmentEnterSessionActionDefinitionSummaryDict]
    env_exit: NotRequired[EnvironmentExitSessionActionDefinitionSummaryDict]
    task_run: NotRequired[TaskRunSessionActionDefinitionSummaryDict]
    sync_input_job_attachments: NotRequired[SyncInputJobAttachmentsSessionActionDefinitionSummaryDict]
