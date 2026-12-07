from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_job_identifier import BatchGetJobIdentifier, BatchGetJobIdentifierDict


class BatchGetJob20231012Request(SdkBaseModel):
    identifiers: list[BatchGetJobIdentifier]
    """The list of job identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetJob20231012RequestDict(TypedDict):
    identifiers: list[BatchGetJobIdentifierDict]
