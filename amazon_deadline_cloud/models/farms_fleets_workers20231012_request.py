from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_properties_request import HostPropertiesRequest, HostPropertiesRequestDict


class FarmsFleetsWorkers20231012Request(SdkBaseModel):
    host_properties: Optional[HostPropertiesRequest] = Field(default=UNSET, alias="hostProperties")
    tags: Optional[dict[str, str]] = UNSET
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be
    empty strings."""


class FarmsFleetsWorkers20231012RequestDict(TypedDict):
    host_properties: NotRequired[HostPropertiesRequestDict]
    tags: NotRequired[dict[str, str]]
