from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .get_job_entity_error import GetJobEntityError, GetJobEntityErrorDict
from .job_entity import JobEntity, JobEntityDict


class BatchGetJobEntityResponse(SdkBaseModel):
    entities: list[JobEntity]
    """A list of the job entities, or details, in the batch."""

    errors: list[GetJobEntityError]
    """A list of errors from the job error logs for the batch."""


class BatchGetJobEntityResponseDict(TypedDict):
    entities: list[JobEntityDict]
    errors: list[GetJobEntityErrorDict]
