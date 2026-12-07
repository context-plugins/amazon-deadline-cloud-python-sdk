from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_details_identifiers import EnvironmentDetailsIdentifiers, EnvironmentDetailsIdentifiersDict
from .job_attachment_details_identifiers import JobAttachmentDetailsIdentifiers, JobAttachmentDetailsIdentifiersDict
from .job_details_identifiers import JobDetailsIdentifiers, JobDetailsIdentifiersDict
from .step_details_identifiers import StepDetailsIdentifiers, StepDetailsIdentifiersDict


class JobEntityIdentifiersUnion(SdkBaseModel):
    """Exactly one member is set."""

    job_details: Optional[JobDetailsIdentifiers] = Field(default=UNSET, alias="jobDetails")
    job_attachment_details: Optional[JobAttachmentDetailsIdentifiers] = Field(
        default=UNSET, alias="jobAttachmentDetails"
    )
    step_details: Optional[StepDetailsIdentifiers] = Field(default=UNSET, alias="stepDetails")
    environment_details: Optional[EnvironmentDetailsIdentifiers] = Field(default=UNSET, alias="environmentDetails")


class JobEntityIdentifiersUnionDict(TypedDict):
    job_details: NotRequired[JobDetailsIdentifiersDict]
    job_attachment_details: NotRequired[JobAttachmentDetailsIdentifiersDict]
    step_details: NotRequired[StepDetailsIdentifiersDict]
    environment_details: NotRequired[EnvironmentDetailsIdentifiersDict]
