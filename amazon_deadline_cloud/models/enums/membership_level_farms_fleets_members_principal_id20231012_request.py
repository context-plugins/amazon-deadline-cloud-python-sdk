from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelFarmsFleetsMembersPrincipalId20231012Request(str, Enum):
    """The principal's membership level for the associated fleet."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelFarmsFleetsMembersPrincipalId20231012RequestOrStr: TypeAlias = Annotated[
    MembershipLevelFarmsFleetsMembersPrincipalId20231012Request | str,
    open_enum_validator(MembershipLevelFarmsFleetsMembersPrincipalId20231012Request),
]
