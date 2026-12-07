from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeJobMember(str, Enum):
    """The principal type of the job member."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeJobMemberOrStr: TypeAlias = Annotated[
    PrincipalTypeJobMember | str, open_enum_validator(PrincipalTypeJobMember)
]
