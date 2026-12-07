from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_job_error import BatchGetJobError, BatchGetJobErrorDict
from .batch_get_job_item import BatchGetJobItem, BatchGetJobItemDict


class BatchGetJobResponse(SdkBaseModel):
    jobs: list[BatchGetJobItem]
    """A list of jobs that were successfully retrieved."""

    errors: list[BatchGetJobError]
    """A list of errors for jobs that could not be retrieved."""


class BatchGetJobResponseDict(TypedDict):
    jobs: list[BatchGetJobItemDict]
    errors: list[BatchGetJobErrorDict]
