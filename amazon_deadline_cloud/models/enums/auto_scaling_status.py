from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingStatus(str, Enum):
    """The Auto Scaling status of a fleet."""

    GROWING = "GROWING"
    STEADY = "STEADY"
    SHRINKING = "SHRINKING"

    __str__ = str.__str__


AutoScalingStatusOrStr: TypeAlias = Annotated[AutoScalingStatus | str, open_enum_validator(AutoScalingStatus)]
