from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelFarmsMembers20231012Request(str, Enum):
    """The principal's membership level for the associated farm."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelFarmsMembers20231012RequestOrStr: TypeAlias = Annotated[
    MembershipLevelFarmsMembers20231012Request | str, open_enum_validator(MembershipLevelFarmsMembers20231012Request)
]
