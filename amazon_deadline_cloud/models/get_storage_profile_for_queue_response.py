from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.os_family_aws_deadline_cloud_storage_profiles_api import OsFamilyAwsDeadlineCloudStorageProfilesApiOrStr
from .file_system_location import FileSystemLocation, FileSystemLocationDict


class GetStorageProfileForQueueResponse(SdkBaseModel):
    storage_profile_id: str = Field(alias="storageProfileId")
    """The storage profile ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the storage profile connected to a queue. This field can store any content. Escape or encode
    this content before displaying it on a webpage or any other system that might interpret the content of this
    field."""

    os_family: OsFamilyAwsDeadlineCloudStorageProfilesApiOrStr = Field(alias="osFamily")
    """The operating system of the storage profile in the queue."""

    file_system_locations: Optional[list[FileSystemLocation]] = Field(default=UNSET, alias="fileSystemLocations")
    """The location of the files for the storage profile within the queue."""


class GetStorageProfileForQueueResponseDict(TypedDict):
    storage_profile_id: str
    display_name: str
    os_family: OsFamilyAwsDeadlineCloudStorageProfilesApiOrStr
    file_system_locations: NotRequired[list[FileSystemLocationDict]]
