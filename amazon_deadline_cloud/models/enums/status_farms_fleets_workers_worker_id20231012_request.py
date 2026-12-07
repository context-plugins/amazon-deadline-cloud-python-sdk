from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFarmsFleetsWorkersWorkerId20231012Request(str, Enum):
    """The worker status to update."""

    STARTED = "STARTED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusFarmsFleetsWorkersWorkerId20231012RequestOrStr: TypeAlias = Annotated[
    StatusFarmsFleetsWorkersWorkerId20231012Request | str,
    open_enum_validator(StatusFarmsFleetsWorkersWorkerId20231012Request),
]
