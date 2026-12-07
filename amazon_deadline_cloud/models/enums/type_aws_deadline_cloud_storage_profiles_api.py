from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsDeadlineCloudStorageProfilesApi(str, Enum):
    """The type of file."""

    SHARED = "SHARED"
    LOCAL = "LOCAL"

    __str__ = str.__str__


TypeAwsDeadlineCloudStorageProfilesApiOrStr: TypeAlias = Annotated[
    TypeAwsDeadlineCloudStorageProfilesApi | str, open_enum_validator(TypeAwsDeadlineCloudStorageProfilesApi)
]
