from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelQueueMember(str, Enum):
    """The queue member's membership level."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelQueueMemberOrStr: TypeAlias = Annotated[
    MembershipLevelQueueMember | str, open_enum_validator(MembershipLevelQueueMember)
]
