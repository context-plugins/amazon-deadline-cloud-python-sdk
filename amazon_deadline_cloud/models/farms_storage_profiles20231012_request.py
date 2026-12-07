from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.os_family_farms_storage_profiles20231012_request import OsFamilyFarmsStorageProfiles20231012RequestOrStr
from .file_system_location import FileSystemLocation, FileSystemLocationDict


class FarmsStorageProfiles20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the storage profile. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    os_family: OsFamilyFarmsStorageProfiles20231012RequestOrStr = Field(alias="osFamily")
    """The type of operating system (OS) for the storage profile."""

    file_system_locations: Optional[list[FileSystemLocation]] = Field(default=UNSET, alias="fileSystemLocations")
    """File system paths to include in the storage profile."""


class FarmsStorageProfiles20231012RequestDict(TypedDict):
    display_name: str
    os_family: OsFamilyFarmsStorageProfiles20231012RequestOrStr
    file_system_locations: NotRequired[list[FileSystemLocationDict]]
