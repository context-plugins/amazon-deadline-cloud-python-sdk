from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudSearchApi(str, Enum):
    """The status of the worker search."""

    CREATED = "CREATED"
    STARTED = "STARTED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    NOT_RESPONDING = "NOT_RESPONDING"
    NOT_COMPATIBLE = "NOT_COMPATIBLE"
    RUNNING = "RUNNING"
    IDLE = "IDLE"

    __str__ = str.__str__


StatusAwsDeadlineCloudSearchApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudSearchApi | str, open_enum_validator(StatusAwsDeadlineCloudSearchApi)
]
