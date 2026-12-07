from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetLifecycleStatusSessionSummary(str, Enum):
    """The target life cycle status for the session."""

    ENDED = "ENDED"

    __str__ = str.__str__


TargetLifecycleStatusSessionSummaryOrStr: TypeAlias = Annotated[
    TargetLifecycleStatusSessionSummary | str, open_enum_validator(TargetLifecycleStatusSessionSummary)
]
