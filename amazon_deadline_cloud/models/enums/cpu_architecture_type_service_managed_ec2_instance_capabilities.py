from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuArchitectureTypeServiceManagedEc2InstanceCapabilities(str, Enum):
    """The CPU architecture type."""

    X86_64 = "x86_64"
    ARM64 = "arm64"

    __str__ = str.__str__


CpuArchitectureTypeServiceManagedEc2InstanceCapabilitiesOrStr: TypeAlias = Annotated[
    CpuArchitectureTypeServiceManagedEc2InstanceCapabilities | str,
    open_enum_validator(CpuArchitectureTypeServiceManagedEc2InstanceCapabilities),
]
