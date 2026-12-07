from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetWorkerIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the worker."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID of the worker."""

    worker_id: str = Field(alias="workerId")
    """The worker ID."""


class BatchGetWorkerIdentifierDict(TypedDict):
    farm_id: str
    fleet_id: str
    worker_id: str
