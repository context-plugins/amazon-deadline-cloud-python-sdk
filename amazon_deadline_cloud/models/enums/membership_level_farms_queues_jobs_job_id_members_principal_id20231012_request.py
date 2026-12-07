from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelFarmsQueuesJobsJobIdMembersPrincipalId20231012Request(str, Enum):
    """The principal's membership level for the associated job."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelFarmsQueuesJobsJobIdMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    MembershipLevelFarmsQueuesJobsJobIdMembersPrincipalId20231012Request | str,
    open_enum_validator(MembershipLevelFarmsQueuesJobsJobIdMembersPrincipalId20231012Request),
]
