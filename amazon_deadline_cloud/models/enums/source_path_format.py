from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourcePathFormat(str, Enum):
    """The source path format."""

    WINDOWS = "windows"
    POSIX = "posix"

    __str__ = str.__str__


SourcePathFormatOrStr: TypeAlias = Annotated[SourcePathFormat | str, open_enum_validator(SourcePathFormat)]
