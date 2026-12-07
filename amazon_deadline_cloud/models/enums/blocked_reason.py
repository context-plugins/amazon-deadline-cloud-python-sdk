from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlockedReason(str, Enum):
    """The reason the queue was blocked."""

    NO_BUDGET_CONFIGURED = "NO_BUDGET_CONFIGURED"
    BUDGET_THRESHOLD_REACHED = "BUDGET_THRESHOLD_REACHED"

    __str__ = str.__str__


BlockedReasonOrStr: TypeAlias = Annotated[BlockedReason | str, open_enum_validator(BlockedReason)]
