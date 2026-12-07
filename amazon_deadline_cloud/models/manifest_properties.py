from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.root_path_format import RootPathFormatOrStr


class ManifestProperties(SdkBaseModel):
    file_system_location_name: Optional[str] = Field(default=UNSET, alias="fileSystemLocationName")
    """The file system location name."""

    root_path: str = Field(alias="rootPath")
    """The file's root path."""

    root_path_format: RootPathFormatOrStr = Field(alias="rootPathFormat")
    """The format of the root path."""

    output_relative_directories: Optional[list[str]] = Field(default=UNSET, alias="outputRelativeDirectories")
    """The file path relative to the directory."""

    input_manifest_path: Optional[str] = Field(default=UNSET, alias="inputManifestPath")
    """The file path."""

    input_manifest_hash: Optional[str] = Field(default=UNSET, alias="inputManifestHash")
    """The hash value of the file."""


class ManifestPropertiesDict(TypedDict):
    file_system_location_name: NotRequired[str]
    root_path: str
    root_path_format: RootPathFormatOrStr
    output_relative_directories: NotRequired[list[str]]
    input_manifest_path: NotRequired[str]
    input_manifest_hash: NotRequired[str]
