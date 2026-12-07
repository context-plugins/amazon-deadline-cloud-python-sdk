from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FarmsQueuesJobsJobIdSessionsSessionId20231012Request(SdkBaseModel):
    target_lifecycle_status: Literal["ENDED"] = Field(default="ENDED", alias="targetLifecycleStatus")
    """The life cycle status to update in the session."""


class FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict(TypedDict):
    target_lifecycle_status: Literal["ENDED"]
