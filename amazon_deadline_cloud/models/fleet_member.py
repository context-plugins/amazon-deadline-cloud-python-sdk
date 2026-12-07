from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.membership_level_fleet_member import MembershipLevelFleetMemberOrStr
from .enums.principal_type_fleet_member import PrincipalTypeFleetMemberOrStr


class FleetMember(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""

    principal_id: str = Field(alias="principalId")
    """The principal ID of the fleet member."""

    principal_type: PrincipalTypeFleetMemberOrStr = Field(alias="principalType")
    """The principal type of the fleet member."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The identity store ID."""

    membership_level: MembershipLevelFleetMemberOrStr = Field(alias="membershipLevel")
    """The fleet member's membership level."""


class FleetMemberDict(TypedDict):
    farm_id: str
    fleet_id: str
    principal_id: str
    principal_type: PrincipalTypeFleetMemberOrStr
    identity_store_id: str
    membership_level: MembershipLevelFleetMemberOrStr
