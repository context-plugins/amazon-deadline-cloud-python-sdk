from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFarmResponse(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID."""


class CreateFarmResponseDict(TypedDict):
    farm_id: str
