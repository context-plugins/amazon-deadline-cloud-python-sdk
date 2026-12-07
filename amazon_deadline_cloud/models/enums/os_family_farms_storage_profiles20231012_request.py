from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyFarmsStorageProfiles20231012Request(str, Enum):
    """The type of operating system (OS) for the storage profile."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyFarmsStorageProfiles20231012RequestOrStr: TypeAlias = Annotated[
    OsFamilyFarmsStorageProfiles20231012Request | str, open_enum_validator(OsFamilyFarmsStorageProfiles20231012Request)
]
