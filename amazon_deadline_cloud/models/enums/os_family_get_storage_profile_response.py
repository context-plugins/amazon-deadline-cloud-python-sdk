from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyGetStorageProfileResponse(str, Enum):
    """The operating system (OS) for the storage profile."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyGetStorageProfileResponseOrStr: TypeAlias = Annotated[
    OsFamilyGetStorageProfileResponse | str, open_enum_validator(OsFamilyGetStorageProfileResponse)
]
