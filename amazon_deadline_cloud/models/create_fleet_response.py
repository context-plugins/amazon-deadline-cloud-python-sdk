from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFleetResponse(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""


class CreateFleetResponseDict(TypedDict):
    fleet_id: str
