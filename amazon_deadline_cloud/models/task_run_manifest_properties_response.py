from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskRunManifestPropertiesResponse(SdkBaseModel):
    output_manifest_path: Optional[str] = Field(default=UNSET, alias="outputManifestPath")
    """The manifest file path."""

    output_manifest_hash: Optional[str] = Field(default=UNSET, alias="outputManifestHash")
    """The hash value of the file."""


class TaskRunManifestPropertiesResponseDict(TypedDict):
    output_manifest_path: NotRequired[str]
    output_manifest_hash: NotRequired[str]
