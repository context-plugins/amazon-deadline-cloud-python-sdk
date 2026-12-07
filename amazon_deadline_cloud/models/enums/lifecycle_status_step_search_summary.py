from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusStepSearchSummary(str, Enum):
    """The life cycle status."""

    CREATE_COMPLETE = "CREATE_COMPLETE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"

    __str__ = str.__str__


LifecycleStatusStepSearchSummaryOrStr: TypeAlias = Annotated[
    LifecycleStatusStepSearchSummary | str, open_enum_validator(LifecycleStatusStepSearchSummary)
]
