from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileSystem(str, Enum):
    """The file system location for the attachments."""

    COPIED = "COPIED"
    VIRTUAL = "VIRTUAL"

    __str__ = str.__str__


FileSystemOrStr: TypeAlias = Annotated[FileSystem | str, open_enum_validator(FileSystem)]
