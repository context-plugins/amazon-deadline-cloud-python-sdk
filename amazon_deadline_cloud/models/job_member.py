from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.membership_level_job_member import MembershipLevelJobMemberOrStr
from .enums.principal_type_job_member import PrincipalTypeJobMemberOrStr


class JobMember(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID."""

    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    job_id: str = Field(alias="jobId")
    """The job ID."""

    principal_id: str = Field(alias="principalId")
    """The principal ID of the job member."""

    principal_type: PrincipalTypeJobMemberOrStr = Field(alias="principalType")
    """The principal type of the job member."""

    identity_store_id: str = Field(alias="identityStoreId")
    """The identity store ID."""

    membership_level: MembershipLevelJobMemberOrStr = Field(alias="membershipLevel")
    """The job member's membership level."""


class JobMemberDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    principal_id: str
    principal_type: PrincipalTypeJobMemberOrStr
    identity_store_id: str
    membership_level: MembershipLevelJobMemberOrStr
