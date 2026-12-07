from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_session_identifier import BatchGetSessionIdentifier, BatchGetSessionIdentifierDict


class BatchGetSession20231012Request(SdkBaseModel):
    identifiers: list[BatchGetSessionIdentifier]
    """The list of session identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetSession20231012RequestDict(TypedDict):
    identifiers: list[BatchGetSessionIdentifierDict]
