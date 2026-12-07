from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyStorageProfileSummary(str, Enum):
    """The operating system (OS) family."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyStorageProfileSummaryOrStr: TypeAlias = Annotated[
    OsFamilyStorageProfileSummary | str, open_enum_validator(OsFamilyStorageProfileSummary)
]
