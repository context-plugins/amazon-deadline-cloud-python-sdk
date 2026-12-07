from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonAwsDeadlineCloudFleetsApi(str, Enum):
    """A description of the error."""

    CONFLICT_EXCEPTION = "CONFLICT_EXCEPTION"
    CONCURRENT_MODIFICATION = "CONCURRENT_MODIFICATION"
    RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"
    RESOURCE_IN_USE = "RESOURCE_IN_USE"
    STATUS_CONFLICT = "STATUS_CONFLICT"

    __str__ = str.__str__


ReasonAwsDeadlineCloudFleetsApiOrStr: TypeAlias = Annotated[
    ReasonAwsDeadlineCloudFleetsApi | str, open_enum_validator(ReasonAwsDeadlineCloudFleetsApi)
]
