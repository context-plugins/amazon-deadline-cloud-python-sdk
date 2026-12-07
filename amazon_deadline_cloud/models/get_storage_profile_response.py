from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.os_family_get_storage_profile_response import OsFamilyGetStorageProfileResponseOrStr
from .file_system_location import FileSystemLocation, FileSystemLocationDict


class GetStorageProfileResponse(SdkBaseModel):
    storage_profile_id: str = Field(alias="storageProfileId")
    """The storage profile ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the storage profile. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    os_family: OsFamilyGetStorageProfileResponseOrStr = Field(alias="osFamily")
    """The operating system (OS) for the storage profile."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    file_system_locations: Optional[list[FileSystemLocation]] = Field(default=UNSET, alias="fileSystemLocations")
    """The location of the files for the storage profile."""


class GetStorageProfileResponseDict(TypedDict):
    storage_profile_id: str
    display_name: str
    os_family: OsFamilyGetStorageProfileResponseOrStr
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    file_system_locations: NotRequired[list[FileSystemLocationDict]]
