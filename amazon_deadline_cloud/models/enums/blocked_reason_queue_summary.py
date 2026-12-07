from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlockedReasonQueueSummary(str, Enum):
    """The reason the queue is blocked, if applicable."""

    NO_BUDGET_CONFIGURED = "NO_BUDGET_CONFIGURED"
    BUDGET_THRESHOLD_REACHED = "BUDGET_THRESHOLD_REACHED"

    __str__ = str.__str__


BlockedReasonQueueSummaryOrStr: TypeAlias = Annotated[
    BlockedReasonQueueSummary | str, open_enum_validator(BlockedReasonQueueSummary)
]
