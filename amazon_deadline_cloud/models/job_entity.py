from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_details_entity import EnvironmentDetailsEntity, EnvironmentDetailsEntityDict
from .job_attachment_details_entity import JobAttachmentDetailsEntity, JobAttachmentDetailsEntityDict
from .job_details_entity import JobDetailsEntity, JobDetailsEntityDict
from .step_details_entity import StepDetailsEntity, StepDetailsEntityDict


class JobEntity(SdkBaseModel):
    """Exactly one member is set."""

    job_details: Optional[JobDetailsEntity] = Field(default=UNSET, alias="jobDetails")
    job_attachment_details: Optional[JobAttachmentDetailsEntity] = Field(default=UNSET, alias="jobAttachmentDetails")
    step_details: Optional[StepDetailsEntity] = Field(default=UNSET, alias="stepDetails")
    environment_details: Optional[EnvironmentDetailsEntity] = Field(default=UNSET, alias="environmentDetails")


class JobEntityDict(TypedDict):
    job_details: NotRequired[JobDetailsEntityDict]
    job_attachment_details: NotRequired[JobAttachmentDetailsEntityDict]
    step_details: NotRequired[StepDetailsEntityDict]
    environment_details: NotRequired[EnvironmentDetailsEntityDict]
