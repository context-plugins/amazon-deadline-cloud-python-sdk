from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MembershipLevel(str, Enum):
    """The farm member's membership level."""

    VIEWER = "VIEWER"
    CONTRIBUTOR = "CONTRIBUTOR"
    OWNER = "OWNER"
    MANAGER = "MANAGER"

    __str__ = str.__str__


MembershipLevelOrStr: TypeAlias = Annotated[MembershipLevel | str, open_enum_validator(MembershipLevel)]
