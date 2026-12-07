from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeFarmsQueuesJobsJobIdMembersPrincipalId20231012Request(str, Enum):
    """The member's principal type to associate with the job."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeFarmsQueuesJobsJobIdMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    PrincipalTypeFarmsQueuesJobsJobIdMembersPrincipalId20231012Request | str,
    open_enum_validator(PrincipalTypeFarmsQueuesJobsJobIdMembersPrincipalId20231012Request),
]
