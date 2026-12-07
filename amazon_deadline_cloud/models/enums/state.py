from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The state of the volume."""

    PENDING_CREATION = "PENDING_CREATION"
    PENDING_ATTACHMENT = "PENDING_ATTACHMENT"
    IN_USE = "IN_USE"
    AVAILABLE = "AVAILABLE"
    PENDING_DELETION = "PENDING_DELETION"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
