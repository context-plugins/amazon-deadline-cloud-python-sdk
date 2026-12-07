from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfile(str, Enum):
    """The OS system to update."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfileOrStr: TypeAlias = Annotated[
    OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfile | str,
    open_enum_validator(OsFamilyFarmsStorageProfiles20231012RequestUpdateStorageProfile),
]
