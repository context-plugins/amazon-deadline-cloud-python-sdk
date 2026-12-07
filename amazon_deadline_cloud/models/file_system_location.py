from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_aws_deadline_cloud_storage_profiles_api import TypeAwsDeadlineCloudStorageProfilesApiOrStr


class FileSystemLocation(SdkBaseModel):
    name: str
    """The location name."""

    path: str
    """The file path."""

    type_: TypeAwsDeadlineCloudStorageProfilesApiOrStr = Field(alias="type")
    """The type of file."""


class FileSystemLocationDict(TypedDict):
    name: str
    path: str
    type_: TypeAwsDeadlineCloudStorageProfilesApiOrStr
