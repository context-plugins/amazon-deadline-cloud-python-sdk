from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_session_action_error import BatchGetSessionActionError, BatchGetSessionActionErrorDict
from .batch_get_session_action_item import BatchGetSessionActionItem, BatchGetSessionActionItemDict


class BatchGetSessionActionResponse(SdkBaseModel):
    session_actions: list[BatchGetSessionActionItem] = Field(alias="sessionActions")
    """A list of session actions that were successfully retrieved."""

    errors: list[BatchGetSessionActionError]
    """A list of errors for session actions that could not be retrieved."""


class BatchGetSessionActionResponseDict(TypedDict):
    session_actions: list[BatchGetSessionActionItemDict]
    errors: list[BatchGetSessionActionErrorDict]
