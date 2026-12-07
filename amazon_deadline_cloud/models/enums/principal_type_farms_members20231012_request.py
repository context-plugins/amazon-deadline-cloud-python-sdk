from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeFarmsMembers20231012Request(str, Enum):
    """The principal type of the member to associate with the farm."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeFarmsMembers20231012RequestOrStr: TypeAlias = Annotated[
    PrincipalTypeFarmsMembers20231012Request | str, open_enum_validator(PrincipalTypeFarmsMembers20231012Request)
]
