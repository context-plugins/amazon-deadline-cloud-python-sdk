from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateWorkerResponse(SdkBaseModel):
    worker_id: str = Field(alias="workerId")
    """The worker ID."""


class CreateWorkerResponseDict(TypedDict):
    worker_id: str
