from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code_internal_server_error_exception_without_access_denied_exception import (
    CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr,
)


class BatchGetWorkerError(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the worker that could not be retrieved."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID of the worker that could not be retrieved."""

    worker_id: str = Field(alias="workerId")
    """The worker ID of the worker that could not be retrieved."""

    code: CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr
    """The error code."""

    message: str
    """The error message."""


class BatchGetWorkerErrorDict(TypedDict):
    farm_id: str
    fleet_id: str
    worker_id: str
    code: CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr
    message: str
