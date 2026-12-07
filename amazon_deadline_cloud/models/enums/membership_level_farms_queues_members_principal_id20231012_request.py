from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelFarmsQueuesMembersPrincipalId20231012Request(str, Enum):
    """The principal's membership level for the associated queue."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelFarmsQueuesMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    MembershipLevelFarmsQueuesMembersPrincipalId20231012Request | str,
    open_enum_validator(MembershipLevelFarmsQueuesMembersPrincipalId20231012Request),
]
