from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MonitorsSettings20231012Request(SdkBaseModel):
    settings: dict[str, str]
    """The monitor settings to update as key-value pairs. Keys present in the request are upserted; keys absent are left
    unchanged. Send an empty string value to delete a key."""


class MonitorsSettings20231012RequestDict(TypedDict):
    settings: dict[str, str]
