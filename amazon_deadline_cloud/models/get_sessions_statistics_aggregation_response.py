from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_get_sessions_statistics_aggregation_response import (
    StatusGetSessionsStatisticsAggregationResponseOrStr,
)
from .statistics import Statistics, StatisticsDict


class GetSessionsStatisticsAggregationResponse(SdkBaseModel):
    statistics: Optional[list[Statistics]] = UNSET
    """The statistics for the specified fleets or queues."""

    status: StatusGetSessionsStatisticsAggregationResponseOrStr
    """The status of the aggregated results. An aggregation may fail or time out if the results are too large. If this
    happens, you can call the StartSessionsStatisticsAggregation operation after you reduce the aggregation time frame,
    reduce the number of queues or fleets in the aggregation, or increase the period length. If you call the
    StartSessionsStatisticsAggregation operation when the status is IN_PROGRESS, you will receive a
    ThrottlingException."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message that describes the status."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If Deadline Cloud returns nextToken, then there are more results available. The value of nextToken is a unique
    pagination token for each page. To retrieve the next page, call the operation again using the returned token. Keep
    all other arguments unchanged. If no results remain, then nextToken is set to null. Each pagination token expires
    after 24 hours. If you provide a token that isn't valid, then you receive an HTTP 400 ValidationException error."""


class GetSessionsStatisticsAggregationResponseDict(TypedDict):
    statistics: NotRequired[list[StatisticsDict]]
    status: StatusGetSessionsStatisticsAggregationResponseOrStr
    status_message: NotRequired[str]
    next_token: NotRequired[str]
