from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_session_action_identifier import BatchGetSessionActionIdentifier, BatchGetSessionActionIdentifierDict


class BatchGetSessionAction20231012Request(SdkBaseModel):
    identifiers: list[BatchGetSessionActionIdentifier]
    """The list of session action identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetSessionAction20231012RequestDict(TypedDict):
    identifiers: list[BatchGetSessionActionIdentifierDict]
