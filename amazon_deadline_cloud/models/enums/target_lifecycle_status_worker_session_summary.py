from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetLifecycleStatusWorkerSessionSummary(str, Enum):
    """The life cycle status"""

    ENDED = "ENDED"

    __str__ = str.__str__


TargetLifecycleStatusWorkerSessionSummaryOrStr: TypeAlias = Annotated[
    TargetLifecycleStatusWorkerSessionSummary | str, open_enum_validator(TargetLifecycleStatusWorkerSessionSummary)
]
