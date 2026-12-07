from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatusFarmsQueuesJobs20231012Request(str, Enum):
    """The initial job status when it is created. Jobs that are created with a SUSPENDED status will not run until
    manually requeued."""

    READY = "READY"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


TargetTaskRunStatusFarmsQueuesJobs20231012RequestOrStr: TypeAlias = Annotated[
    TargetTaskRunStatusFarmsQueuesJobs20231012Request | str,
    open_enum_validator(TargetTaskRunStatusFarmsQueuesJobs20231012Request),
]
