from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.group_by import GroupByOrStr
from .enums.period import PeriodOrStr
from .enums.statistics_farms_sessions_statistics_aggregation20231012_request import (
    StatisticsFarmsSessionsStatisticsAggregation20231012RequestOrStr,
)
from .sessions_statistics_resources import SessionsStatisticsResources, SessionsStatisticsResourcesDict


class FarmsSessionsStatisticsAggregation20231012Request(SdkBaseModel):
    resource_ids: SessionsStatisticsResources = Field(alias="resourceIds")
    """Exactly one member is set."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The Linux timestamp of the date and time that the statistics start."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The Linux timestamp of the date and time that the statistics end."""

    timezone: Optional[str] = UNSET
    """The time zone to use for the statistics. Use UTC notation such as "UTC+8."
    """

    period: Optional[PeriodOrStr] = UNSET
    """The period to aggregate the statistics."""

    group_by: list[GroupByOrStr] = Field(alias="groupBy")
    """The field to use to group the statistics."""

    statistics: list[StatisticsFarmsSessionsStatisticsAggregation20231012RequestOrStr]
    """One to four statistics to return."""


class FarmsSessionsStatisticsAggregation20231012RequestDict(TypedDict):
    resource_ids: SessionsStatisticsResourcesDict
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    timezone: NotRequired[str]
    period: NotRequired[PeriodOrStr]
    group_by: list[GroupByOrStr]
    statistics: list[StatisticsFarmsSessionsStatisticsAggregation20231012RequestOrStr]
