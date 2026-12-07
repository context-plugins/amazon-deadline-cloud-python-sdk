from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_parameter_value import TaskParameterValue, TaskParameterValueDict


class AssignedTaskRunSessionActionDefinition(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task ID."""

    step_id: str = Field(alias="stepId")
    """The step ID."""

    parameters: dict[str, TaskParameterValue]
    """The parameters to include."""


class AssignedTaskRunSessionActionDefinitionDict(TypedDict):
    task_id: NotRequired[str]
    step_id: str
    parameters: dict[str, TaskParameterValueDict]
