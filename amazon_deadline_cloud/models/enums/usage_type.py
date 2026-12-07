from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageType(str, Enum):
    """The type of usage for the statistics."""

    COMPUTE = "COMPUTE"
    LICENSE = "LICENSE"
    PERSISTENT_VOLUME = "PERSISTENT_VOLUME"

    __str__ = str.__str__


UsageTypeOrStr: TypeAlias = Annotated[UsageType | str, open_enum_validator(UsageType)]
