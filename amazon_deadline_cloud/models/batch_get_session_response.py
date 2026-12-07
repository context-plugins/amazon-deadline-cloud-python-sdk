from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_session_error import BatchGetSessionError, BatchGetSessionErrorDict
from .batch_get_session_item import BatchGetSessionItem, BatchGetSessionItemDict


class BatchGetSessionResponse(SdkBaseModel):
    sessions: list[BatchGetSessionItem]
    """A list of sessions that were successfully retrieved."""

    errors: list[BatchGetSessionError]
    """A list of errors for sessions that could not be retrieved."""


class BatchGetSessionResponseDict(TypedDict):
    sessions: list[BatchGetSessionItemDict]
    errors: list[BatchGetSessionErrorDict]
