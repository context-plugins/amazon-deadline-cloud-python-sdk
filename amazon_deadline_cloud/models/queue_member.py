from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.membership_level_queue_member import MembershipLevelQueueMemberOrStr
from .enums.principal_type_queue_member import PrincipalTypeQueueMemberOrStr


class QueueMember(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID."""

    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    principal_id: str = Field(alias="principalId")
    """The principal ID of the queue member."""

    principal_type: PrincipalTypeQueueMemberOrStr = Field(alias="principalType")
    """The principal type of the queue member."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The identity store ID."""

    membership_level: MembershipLevelQueueMemberOrStr = Field(alias="membershipLevel")
    """The queue member's membership level."""


class QueueMemberDict(TypedDict):
    farm_id: str
    queue_id: str
    principal_id: str
    principal_type: PrincipalTypeQueueMemberOrStr
    identity_store_id: str
    membership_level: MembershipLevelQueueMemberOrStr
