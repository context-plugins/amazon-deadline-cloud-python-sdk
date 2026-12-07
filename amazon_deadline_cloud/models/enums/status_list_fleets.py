from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListFleets(str, Enum):
    ACTIVE = "ACTIVE"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


StatusListFleetsOrStr: TypeAlias = Annotated[StatusListFleets | str, open_enum_validator(StatusListFleets)]
