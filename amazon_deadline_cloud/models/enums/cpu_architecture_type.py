from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuArchitectureType(str, Enum):
    """The CPU architecture type for the customer managed worker capabilities."""

    X86_64 = "x86_64"
    ARM64 = "arm64"

    __str__ = str.__str__


CpuArchitectureTypeOrStr: TypeAlias = Annotated[CpuArchitectureType | str, open_enum_validator(CpuArchitectureType)]
