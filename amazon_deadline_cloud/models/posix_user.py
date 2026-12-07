from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PosixUser(SdkBaseModel):
    user: str
    """The name of the POSIX user."""

    group: str
    """The name of the POSIX user's group."""


class PosixUserDict(TypedDict):
    user: str
    group: str
