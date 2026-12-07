from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompletedStatus(str, Enum):
    """The status of the session upon completion."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"
    CANCELED = "CANCELED"
    NEVER_ATTEMPTED = "NEVER_ATTEMPTED"

    __str__ = str.__str__


CompletedStatusOrStr: TypeAlias = Annotated[CompletedStatus | str, open_enum_validator(CompletedStatus)]
