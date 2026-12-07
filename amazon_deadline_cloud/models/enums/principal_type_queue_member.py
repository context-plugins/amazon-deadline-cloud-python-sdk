from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeQueueMember(str, Enum):
    """The principal type of the queue member."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeQueueMemberOrStr: TypeAlias = Annotated[
    PrincipalTypeQueueMember | str, open_enum_validator(PrincipalTypeQueueMember)
]
