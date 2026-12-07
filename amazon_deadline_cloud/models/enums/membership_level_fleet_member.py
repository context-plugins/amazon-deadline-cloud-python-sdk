from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelFleetMember(str, Enum):
    """The fleet member's membership level."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelFleetMemberOrStr: TypeAlias = Annotated[
    MembershipLevelFleetMember | str, open_enum_validator(MembershipLevelFleetMember)
]
