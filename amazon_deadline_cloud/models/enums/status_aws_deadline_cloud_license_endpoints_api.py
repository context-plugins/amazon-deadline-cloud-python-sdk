from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudLicenseEndpointsApi(str, Enum):
    """The status of the license endpoint."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    READY = "READY"
    NOT_READY = "NOT_READY"

    __str__ = str.__str__


StatusAwsDeadlineCloudLicenseEndpointsApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudLicenseEndpointsApi | str, open_enum_validator(StatusAwsDeadlineCloudLicenseEndpointsApi)
]
