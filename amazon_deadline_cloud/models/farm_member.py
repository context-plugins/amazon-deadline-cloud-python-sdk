from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.membership_level import MembershipLevelOrStr
from .enums.principal_type import PrincipalTypeOrStr


class FarmMember(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the farm member."""

    principal_id: str = Field(alias="principalId")
    """The principal ID of the farm member."""

    principal_type: PrincipalTypeOrStr = Field(alias="principalType")
    """The principal type of the farm member."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The identity store ID of the farm member."""

    membership_level: MembershipLevelOrStr = Field(alias="membershipLevel")
    """The farm member's membership level."""


class FarmMemberDict(TypedDict):
    farm_id: str
    principal_id: str
    principal_type: PrincipalTypeOrStr
    identity_store_id: str
    membership_level: MembershipLevelOrStr
