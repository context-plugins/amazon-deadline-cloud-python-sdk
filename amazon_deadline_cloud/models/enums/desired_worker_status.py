from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredWorkerStatus(str, Enum):
    """The status to update the worker to."""

    STOPPED = "STOPPED"

    __str__ = str.__str__


DesiredWorkerStatusOrStr: TypeAlias = Annotated[DesiredWorkerStatus | str, open_enum_validator(DesiredWorkerStatus)]
