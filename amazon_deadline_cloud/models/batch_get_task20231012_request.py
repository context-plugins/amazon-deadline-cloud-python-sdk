from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_task_identifier import BatchGetTaskIdentifier, BatchGetTaskIdentifierDict


class BatchGetTask20231012Request(SdkBaseModel):
    identifiers: list[BatchGetTaskIdentifier]
    """The list of task identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetTask20231012RequestDict(TypedDict):
    identifiers: list[BatchGetTaskIdentifierDict]
