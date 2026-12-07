from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_details_error import EnvironmentDetailsError, EnvironmentDetailsErrorDict
from .job_attachment_details_error import JobAttachmentDetailsError, JobAttachmentDetailsErrorDict
from .job_details_error import JobDetailsError, JobDetailsErrorDict
from .step_details_error import StepDetailsError, StepDetailsErrorDict


class GetJobEntityError(SdkBaseModel):
    """Exactly one member is set."""

    job_details: Optional[JobDetailsError] = Field(default=UNSET, alias="jobDetails")
    job_attachment_details: Optional[JobAttachmentDetailsError] = Field(default=UNSET, alias="jobAttachmentDetails")
    step_details: Optional[StepDetailsError] = Field(default=UNSET, alias="stepDetails")
    environment_details: Optional[EnvironmentDetailsError] = Field(default=UNSET, alias="environmentDetails")


class GetJobEntityErrorDict(TypedDict):
    job_details: NotRequired[JobDetailsErrorDict]
    job_attachment_details: NotRequired[JobAttachmentDetailsErrorDict]
    step_details: NotRequired[StepDetailsErrorDict]
    environment_details: NotRequired[EnvironmentDetailsErrorDict]
