from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code import CodeOrStr


class JobAttachmentDetailsError(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    code: CodeOrStr
    """The error code."""

    message: str
    """The error message detailing the error's cause."""


class JobAttachmentDetailsErrorDict(TypedDict):
    job_id: str
    code: CodeOrStr
    message: str
