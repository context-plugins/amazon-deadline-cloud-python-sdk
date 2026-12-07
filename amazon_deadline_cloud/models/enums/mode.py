from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """The Auto Scaling mode for the customer managed fleet."""

    NO_SCALING = "NO_SCALING"
    EVENT_BASED_AUTO_SCALING = "EVENT_BASED_AUTO_SCALING"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
