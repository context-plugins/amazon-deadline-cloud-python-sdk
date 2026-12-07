from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpAddresses(SdkBaseModel):
    ip_v4_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV4Addresses")
    """The IpV4 address of the network."""

    ip_v6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV6Addresses")
    """The IpV6 address for the network and node component."""


class IpAddressesDict(TypedDict):
    ip_v4_addresses: NotRequired[list[str]]
    ip_v6_addresses: NotRequired[list[str]]
