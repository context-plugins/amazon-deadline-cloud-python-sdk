from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_system import FileSystemOrStr
from .manifest_properties import ManifestProperties, ManifestPropertiesDict


class Attachments(SdkBaseModel):
    manifests: list[ManifestProperties]
    """The manifest properties for the attachments."""

    file_system: Optional[FileSystemOrStr] = Field(default=UNSET, alias="fileSystem")
    """The file system location for the attachments."""


class AttachmentsDict(TypedDict):
    manifests: list[ManifestPropertiesDict]
    file_system: NotRequired[FileSystemOrStr]
