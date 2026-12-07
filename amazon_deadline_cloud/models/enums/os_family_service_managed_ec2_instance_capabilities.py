from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyServiceManagedEc2InstanceCapabilities(str, Enum):
    """The operating system (OS) family."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"

    __str__ = str.__str__


OsFamilyServiceManagedEc2InstanceCapabilitiesOrStr: TypeAlias = Annotated[
    OsFamilyServiceManagedEc2InstanceCapabilities | str,
    open_enum_validator(OsFamilyServiceManagedEc2InstanceCapabilities),
]
