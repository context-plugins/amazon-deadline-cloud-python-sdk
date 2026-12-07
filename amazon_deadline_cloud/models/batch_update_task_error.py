from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code_internal_server_error_exception_conflict_exception import (
    CodeInternalServerErrorExceptionConflictExceptionOrStr,
)


class BatchUpdateTaskError(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the task that could not be updated."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the task that could not be updated."""

    job_id: str = Field(alias="jobId")
    """The job ID of the task that could not be updated."""

    step_id: str = Field(alias="stepId")
    """The step ID of the task that could not be updated."""

    task_id: str = Field(alias="taskId")
    """The task ID of the task that could not be updated."""

    code: CodeInternalServerErrorExceptionConflictExceptionOrStr
    """The error code."""

    message: str
    """The error message."""


class BatchUpdateTaskErrorDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    step_id: str
    task_id: str
    code: CodeInternalServerErrorExceptionConflictExceptionOrStr
    message: str
