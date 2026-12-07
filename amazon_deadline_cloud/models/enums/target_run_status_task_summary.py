from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetRunStatusTaskSummary(str, Enum):
    """The run status on which the started."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetRunStatusTaskSummaryOrStr: TypeAlias = Annotated[
    TargetRunStatusTaskSummary | str, open_enum_validator(TargetRunStatusTaskSummary)
]
