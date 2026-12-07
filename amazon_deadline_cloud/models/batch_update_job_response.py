from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_job_error import BatchUpdateJobError, BatchUpdateJobErrorDict


class BatchUpdateJobResponse(SdkBaseModel):
    errors: list[BatchUpdateJobError]
    """A list of errors for jobs that could not be updated."""


class BatchUpdateJobResponseDict(TypedDict):
    errors: list[BatchUpdateJobErrorDict]
