from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.os_family_farms_storage_profiles20231012_request_update_storage_profile import (
    OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfileOrStr,
)
from .file_system_location import FileSystemLocation, FileSystemLocationDict


class FarmsStorageProfiles20231012RequestUpdateStorageProfile(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the storage profile to update. This field can store any content. Escape or encode this
    content before displaying it on a webpage or any other system that might interpret the content of this field."""

    os_family: Optional[OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfileOrStr] = Field(
        default=UNSET, alias="osFamily"
    )
    """The OS system to update."""

    file_system_locations_to_add: Optional[list[FileSystemLocation]] = Field(
        default=UNSET, alias="fileSystemLocationsToAdd"
    )
    """The file system location names to add."""

    file_system_locations_to_remove: Optional[list[FileSystemLocation]] = Field(
        default=UNSET, alias="fileSystemLocationsToRemove"
    )
    """The file system location names to remove."""


class FarmsStorageProfiles20231012RequestUpdateStorageProfileDict(TypedDict):
    display_name: NotRequired[str]
    os_family: NotRequired[OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfileOrStr]
    file_system_locations_to_add: NotRequired[list[FileSystemLocationDict]]
    file_system_locations_to_remove: NotRequired[list[FileSystemLocationDict]]
