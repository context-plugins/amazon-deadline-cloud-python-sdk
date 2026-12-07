from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.membership_level_farms_members20231012_request import MembershipLevelFarmsMembers20231012RequestOrStr
from .enums.principal_type_farms_members20231012_request import PrincipalTypeFarmsMembers20231012RequestOrStr


class FarmsMembers20231012Request(SdkBaseModel):
    principal_type: PrincipalTypeFarmsMembers20231012RequestOrStr = Field(alias="principalType")
    """The principal type of the member to associate with the farm."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The identity store ID of the member to associate with the farm."""

    membership_level: MembershipLevelFarmsMembers20231012RequestOrStr = Field(alias="membershipLevel")
    """The principal's membership level for the associated farm."""

    identity_center_region: Optional[str] = Field(default=UNSET, alias="identityCenterRegion")
    """The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the
    farm."""


class FarmsMembers20231012RequestDict(TypedDict):
    principal_type: PrincipalTypeFarmsMembers20231012RequestOrStr
    identity_store_id: str
    membership_level: MembershipLevelFarmsMembers20231012RequestOrStr
    identity_center_region: NotRequired[str]
