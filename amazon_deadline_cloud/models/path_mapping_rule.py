from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source_path_format import SourcePathFormatOrStr


class PathMappingRule(SdkBaseModel):
    source_path_format: SourcePathFormatOrStr = Field(alias="sourcePathFormat")
    """The source path format."""

    source_path: str = Field(alias="sourcePath")
    """The source path."""

    destination_path: str = Field(alias="destinationPath")
    """The destination path."""


class PathMappingRuleDict(TypedDict):
    source_path_format: SourcePathFormatOrStr
    source_path: str
    destination_path: str
