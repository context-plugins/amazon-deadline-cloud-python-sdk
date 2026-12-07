from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_addresses import IpAddresses, IpAddressesDict


class HostPropertiesRequest(SdkBaseModel):
    ip_addresses: Optional[IpAddresses] = Field(default=UNSET, alias="ipAddresses")
    host_name: Optional[str] = Field(default=UNSET, alias="hostName")
    """The host name."""


class HostPropertiesRequestDict(TypedDict):
    ip_addresses: NotRequired[IpAddressesDict]
    host_name: NotRequired[str]
