from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_farms_queue_limit_associations_limit_id20231012_request import (
    StatusFarmsQueueLimitAssociationsLimitId20231012RequestOrStr,
)


class FarmsQueueLimitAssociationsLimitId20231012Request(SdkBaseModel):
    status: StatusFarmsQueueLimitAssociationsLimitId20231012RequestOrStr
    """Sets the status of the limit. You can mark the limit active, or you can stop usage of the limit and either
    complete existing tasks or cancel any existing tasks immediately."""


class FarmsQueueLimitAssociationsLimitId20231012RequestDict(TypedDict):
    status: StatusFarmsQueueLimitAssociationsLimitId20231012RequestOrStr
