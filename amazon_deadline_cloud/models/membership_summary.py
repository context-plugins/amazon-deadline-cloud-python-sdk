from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .farm_member import FarmMember, FarmMemberDict
from .fleet_member import FleetMember, FleetMemberDict
from .job_member import JobMember, JobMemberDict
from .queue_member import QueueMember, QueueMemberDict


class MembershipSummary(SdkBaseModel):
    """Exactly one member is set."""

    farm: Optional[FarmMember] = UNSET
    queue: Optional[QueueMember] = UNSET
    fleet: Optional[FleetMember] = UNSET
    job: Optional[JobMember] = UNSET


class MembershipSummaryDict(TypedDict):
    farm: NotRequired[FarmMemberDict]
    queue: NotRequired[QueueMemberDict]
    fleet: NotRequired[FleetMemberDict]
    job: NotRequired[JobMemberDict]
