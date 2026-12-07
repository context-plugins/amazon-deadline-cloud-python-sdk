from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_parameter_value import TaskParameterValue, TaskParameterValueDict


class TaskRunSessionActionDefinitionSummary(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task ID."""

    step_id: str = Field(alias="stepId")
    """The step ID."""

    parameters: Optional[dict[str, TaskParameterValue]] = UNSET
    """The parameters of a task run in a session action."""


class TaskRunSessionActionDefinitionSummaryDict(TypedDict):
    task_id: NotRequired[str]
    step_id: str
    parameters: NotRequired[dict[str, TaskParameterValueDict]]
