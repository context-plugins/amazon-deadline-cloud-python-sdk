from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusStepSummary(str, Enum):
    """The life cycle status."""

    CREATE_COMPLETE = "CREATE_COMPLETE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"

    __str__ = str.__str__


LifecycleStatusStepSummaryOrStr: TypeAlias = Annotated[
    LifecycleStatusStepSummary | str, open_enum_validator(LifecycleStatusStepSummary)
]
