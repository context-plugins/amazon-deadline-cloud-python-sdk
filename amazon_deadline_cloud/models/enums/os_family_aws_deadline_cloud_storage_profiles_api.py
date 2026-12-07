from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsFamilyAwsDeadlineCloudStorageProfilesApi(str, Enum):
    """The operating system of the storage profile in the queue."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"
    MACOS = "MACOS"

    __str__ = str.__str__


OsFamilyAwsDeadlineCloudStorageProfilesApiOrStr: TypeAlias = Annotated[
    OsFamilyAwsDeadlineCloudStorageProfilesApi | str, open_enum_validator(OsFamilyAwsDeadlineCloudStorageProfilesApi)
]
