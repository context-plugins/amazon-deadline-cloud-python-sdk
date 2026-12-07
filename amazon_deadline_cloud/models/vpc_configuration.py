from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcConfiguration(SdkBaseModel):
    resource_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceConfigurationArns")
    """The ARNs of the VPC Lattice resource configurations attached to the fleet."""


class VpcConfigurationDict(TypedDict):
    resource_configuration_arns: NotRequired[list[str]]
