from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_task_error import BatchGetTaskError, BatchGetTaskErrorDict
from .batch_get_task_item import BatchGetTaskItem, BatchGetTaskItemDict


class BatchGetTaskResponse(SdkBaseModel):
    tasks: list[BatchGetTaskItem]
    """A list of tasks that were successfully retrieved."""

    errors: list[BatchGetTaskError]
    """A list of errors for tasks that could not be retrieved."""


class BatchGetTaskResponseDict(TypedDict):
    tasks: list[BatchGetTaskItemDict]
    errors: list[BatchGetTaskErrorDict]
