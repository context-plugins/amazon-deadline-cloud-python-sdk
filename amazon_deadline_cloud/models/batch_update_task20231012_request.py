from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_task_item import BatchUpdateTaskItem, BatchUpdateTaskItemDict


class BatchUpdateTask20231012Request(SdkBaseModel):
    tasks: list[BatchUpdateTaskItem]
    """The list of tasks to update. You can specify up to 100 tasks per request."""


class BatchUpdateTask20231012RequestDict(TypedDict):
    tasks: list[BatchUpdateTaskItemDict]
