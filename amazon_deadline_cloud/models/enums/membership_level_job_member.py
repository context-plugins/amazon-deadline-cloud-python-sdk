from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevelJobMember(str, Enum):
    """The job member's membership level."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelJobMemberOrStr: TypeAlias = Annotated[
    MembershipLevelJobMember | str, open_enum_validator(MembershipLevelJobMember)
]
