from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetLifecycleStatus(str, Enum):
    """The target life cycle status for the session."""

    ENDED = "ENDED"

    __str__ = str.__str__


TargetLifecycleStatusOrStr: TypeAlias = Annotated[
    TargetLifecycleStatus | str, open_enum_validator(TargetLifecycleStatus)
]
