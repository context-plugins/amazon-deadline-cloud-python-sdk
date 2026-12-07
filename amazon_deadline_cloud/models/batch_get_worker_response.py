from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_worker_error import BatchGetWorkerError, BatchGetWorkerErrorDict
from .batch_get_worker_item import BatchGetWorkerItem, BatchGetWorkerItemDict


class BatchGetWorkerResponse(SdkBaseModel):
    workers: list[BatchGetWorkerItem]
    """A list of workers that were successfully retrieved."""

    errors: list[BatchGetWorkerError]
    """A list of errors for workers that could not be retrieved."""


class BatchGetWorkerResponseDict(TypedDict):
    workers: list[BatchGetWorkerItemDict]
    errors: list[BatchGetWorkerErrorDict]
