from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeFleetMember(str, Enum):
    """The principal type of the fleet member."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeFleetMemberOrStr: TypeAlias = Annotated[
    PrincipalTypeFleetMember | str, open_enum_validator(PrincipalTypeFleetMember)
]
