from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartSessionsStatisticsAggregationResponse(SdkBaseModel):
    aggregation_id: str = Field(alias="aggregationId")
    """A unique identifier for the aggregated statistics. Use this identifier with the
    GetAggregatedStatisticsForSessions operation to return the statistics."""


class StartSessionsStatisticsAggregationResponseDict(TypedDict):
    aggregation_id: str
