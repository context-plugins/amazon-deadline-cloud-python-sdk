from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code_internal_server_error_exception_without_access_denied_exception import (
    CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr,
)


class BatchGetSessionError(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the session that could not be retrieved."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the session that could not be retrieved."""

    job_id: str = Field(alias="jobId")
    """The job ID of the session that could not be retrieved."""

    session_id: str = Field(alias="sessionId")
    """The session ID of the session that could not be retrieved."""

    code: CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr
    """The error code."""

    message: str
    """The error message."""


class BatchGetSessionErrorDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    session_id: str
    code: CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr
    message: str
