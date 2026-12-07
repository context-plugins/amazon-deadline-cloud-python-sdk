from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetMonitorSettingsResponse(SdkBaseModel):
    settings: dict[str, str]
    """The monitor settings as key-value pairs."""


class GetMonitorSettingsResponseDict(TypedDict):
    settings: dict[str, str]
