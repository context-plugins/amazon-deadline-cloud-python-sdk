from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FleetSoftwareAddOn(SdkBaseModel):
    name: Literal["docker"] = "docker"
    """The name of the software add-on. The supported value is docker."""


class FleetSoftwareAddOnDict(TypedDict):
    name: Literal["docker"]
