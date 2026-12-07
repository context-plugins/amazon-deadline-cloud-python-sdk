from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_worker_identifier import BatchGetWorkerIdentifier, BatchGetWorkerIdentifierDict


class BatchGetWorker20231012Request(SdkBaseModel):
    identifiers: list[BatchGetWorkerIdentifier]
    """The list of worker identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetWorker20231012RequestDict(TypedDict):
    identifiers: list[BatchGetWorkerIdentifierDict]
