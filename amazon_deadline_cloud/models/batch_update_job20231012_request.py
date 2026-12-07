from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_job_item import BatchUpdateJobItem, BatchUpdateJobItemDict


class BatchUpdateJob20231012Request(SdkBaseModel):
    jobs: list[BatchUpdateJobItem]
    """The list of jobs to update. You can specify up to 100 jobs per request."""


class BatchUpdateJob20231012RequestDict(TypedDict):
    jobs: list[BatchUpdateJobItemDict]
