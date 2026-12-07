from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_task_error import BatchUpdateTaskError, BatchUpdateTaskErrorDict


class BatchUpdateTaskResponse(SdkBaseModel):
    errors: list[BatchUpdateTaskError]
    """A list of errors for tasks that could not be updated."""


class BatchUpdateTaskResponseDict(TypedDict):
    errors: list[BatchUpdateTaskErrorDict]
