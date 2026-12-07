from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingStatusGetFleetResponse(str, Enum):
    """The Auto Scaling status of the fleet. Either GROWING, STEADY, or SHRINKING."""

    GROWING = "GROWING"
    STEADY = "STEADY"
    SHRINKING = "SHRINKING"

    __str__ = str.__str__


AutoScalingStatusGetFleetResponseOrStr: TypeAlias = Annotated[
    AutoScalingStatusGetFleetResponse | str, open_enum_validator(AutoScalingStatusGetFleetResponse)
]
