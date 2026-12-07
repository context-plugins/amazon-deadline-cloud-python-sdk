from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.os_family_storage_profile_summary import OsFamilyStorageProfileSummaryOrStr


class StorageProfileSummary(SdkBaseModel):
    storage_profile_id: str = Field(alias="storageProfileId")
    """The storage profile ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the storage profile summary to update. This field can store any content. Escape or encode
    this content before displaying it on a webpage or any other system that might interpret the content of this
    field."""

    os_family: OsFamilyStorageProfileSummaryOrStr = Field(alias="osFamily")
    """The operating system (OS) family."""


class StorageProfileSummaryDict(TypedDict):
    storage_profile_id: str
    display_name: str
    os_family: OsFamilyStorageProfileSummaryOrStr
