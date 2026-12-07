from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RootPathFormat(str, Enum):
    """The format of the root path."""

    WINDOWS = "windows"
    POSIX = "posix"

    __str__ = str.__str__


RootPathFormatOrStr: TypeAlias = Annotated[RootPathFormat | str, open_enum_validator(RootPathFormat)]
