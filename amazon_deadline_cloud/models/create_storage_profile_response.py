from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateStorageProfileResponse(SdkBaseModel):
    storage_profile_id: str = Field(alias="storageProfileId")
    """The storage profile ID."""


class CreateStorageProfileResponseDict(TypedDict):
    storage_profile_id: str
