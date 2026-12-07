from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeFarmsFleetsMembersPrincipalId20231012Request(str, Enum):
    """The member's principal type to associate with the fleet."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeFarmsFleetsMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    PrincipalTypeFarmsFleetsMembersPrincipalId20231012Request | str,
    open_enum_validator(PrincipalTypeFarmsFleetsMembersPrincipalId20231012Request),
]
