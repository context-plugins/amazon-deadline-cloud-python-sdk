from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamily(str, Enum):
    """The operating system (OS) family."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyOrStr: TypeAlias = Annotated[OsFamily | str, open_enum_validator(OsFamily)]
