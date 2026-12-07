from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListQueues(str, Enum):
    IDLE = "IDLE"
    SCHEDULING = "SCHEDULING"
    SCHEDULING_BLOCKED = "SCHEDULING_BLOCKED"

    __str__ = str.__str__


StatusListQueuesOrStr: TypeAlias = Annotated[StatusListQueues | str, open_enum_validator(StatusListQueues)]
