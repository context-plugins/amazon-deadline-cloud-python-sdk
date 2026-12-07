from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attachments import Attachments, AttachmentsDict


class JobAttachmentDetailsEntity(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    attachments: Attachments


class JobAttachmentDetailsEntityDict(TypedDict):
    job_id: str
    attachments: AttachmentsDict
