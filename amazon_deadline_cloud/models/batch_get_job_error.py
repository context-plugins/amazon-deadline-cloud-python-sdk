from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code_internal_server_error_exception import CodeInternalServerErrorExceptionOrStr


class BatchGetJobError(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the job that could not be retrieved."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the job that could not be retrieved."""

    job_id: str = Field(alias="jobId")
    """The job ID of the job that could not be retrieved."""

    code: CodeInternalServerErrorExceptionOrStr
    """The error code."""

    message: str
    """The error message."""


class BatchGetJobErrorDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    code: CodeInternalServerErrorExceptionOrStr
    message: str
