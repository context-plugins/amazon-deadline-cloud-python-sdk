from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.membership_level_farms_queues_members_principal_id20231012_request import (
    MembershipLevelFarmsQueuesMembersPrincipalId20231012RequestOrStr,
)
from .enums.principal_type_farms_queues_members_principal_id20231012_request import (
    PrincipalTypeFarmsQueuesMembersPrincipalId20231012RequestOrStr,
)


class FarmsQueuesMembersPrincipalId20231012Request(SdkBaseModel):
    principal_type: PrincipalTypeFarmsQueuesMembersPrincipalId20231012RequestOrStr = Field(alias="principalType")
    """The member's principal type to associate with the queue."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The member's identity store ID to associate with the queue."""

    membership_level: MembershipLevelFarmsQueuesMembersPrincipalId20231012RequestOrStr = Field(alias="membershipLevel")
    """The principal's membership level for the associated queue."""

    identity_center_region: Optional[str] = Field(default=UNSET, alias="identityCenterRegion")
    """The Region of the IAM Identity Center instance. If not provided, the service defaults to the Region of the
    farm."""


class FarmsQueuesMembersPrincipalId20231012RequestDict(TypedDict):
    principal_type: PrincipalTypeFarmsQueuesMembersPrincipalId20231012RequestOrStr
    identity_store_id: str
    membership_level: MembershipLevelFarmsQueuesMembersPrincipalId20231012RequestOrStr
    identity_center_region: NotRequired[str]
