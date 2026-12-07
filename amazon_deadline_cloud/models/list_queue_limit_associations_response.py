from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue_limit_association_summary import QueueLimitAssociationSummary, QueueLimitAssociationSummaryDict


class ListQueueLimitAssociationsResponse(SdkBaseModel):
    queue_limit_associations: list[QueueLimitAssociationSummary] = Field(alias="queueLimitAssociations")
    """A list of associations between limits and queues in the farm specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If Deadline Cloud returns nextToken, then there are more results available. The value of nextToken is a unique
    pagination token for each page. To retrieve the next page, call the operation again using the returned token. Keep
    all other arguments unchanged. If no results remain, then nextToken is set to null. Each pagination token expires
    after 24 hours. If you provide a token that isn't valid, then you receive an HTTP 400 ValidationException error."""


class ListQueueLimitAssociationsResponseDict(TypedDict):
    queue_limit_associations: list[QueueLimitAssociationSummaryDict]
    next_token: NotRequired[str]
