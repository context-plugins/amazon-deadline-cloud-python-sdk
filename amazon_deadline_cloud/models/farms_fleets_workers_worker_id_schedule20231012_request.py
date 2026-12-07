from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_session_action_info import UpdatedSessionActionInfo, UpdatedSessionActionInfoDict


class FarmsFleetsWorkersWorkerIdSchedule20231012Request(SdkBaseModel):
    updated_session_actions: Optional[dict[str, UpdatedSessionActionInfo]] = Field(
        default=UNSET, alias="updatedSessionActions"
    )
    """The session actions associated with the worker schedule to update."""


class FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict(TypedDict):
    updated_session_actions: NotRequired[dict[str, UpdatedSessionActionInfoDict]]
