from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.target_run_status import TargetRunStatusOrStr


class FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request(SdkBaseModel):
    target_run_status: TargetRunStatusOrStr = Field(alias="targetRunStatus")
    """The run status with which to start the task."""


class FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict(TypedDict):
    target_run_status: TargetRunStatusOrStr
