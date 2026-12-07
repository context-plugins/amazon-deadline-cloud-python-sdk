from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeFarmsQueuesMembersPrincipalId20231012Request(str, Enum):
    """The member's principal type to associate with the queue."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeFarmsQueuesMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    PrincipalTypeFarmsQueuesMembersPrincipalId20231012Request | str,
    open_enum_validator(PrincipalTypeFarmsQueuesMembersPrincipalId20231012Request),
]
