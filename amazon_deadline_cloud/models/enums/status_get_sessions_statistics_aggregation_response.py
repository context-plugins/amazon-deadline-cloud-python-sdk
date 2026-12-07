from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetSessionsStatisticsAggregationResponse(str, Enum):
    """The status of the aggregated results. An aggregation may fail or time out if the results are too large. If this
    happens, you can call the StartSessionsStatisticsAggregation operation after you reduce the aggregation time frame,
    reduce the number of queues or fleets in the aggregation, or increase the period length. If you call the
    StartSessionsStatisticsAggregation operation when the status is IN_PROGRESS, you will receive a
    ThrottlingException."""

    IN_PROGRESS = "IN_PROGRESS"
    TIMEOUT = "TIMEOUT"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusGetSessionsStatisticsAggregationResponseOrStr: TypeAlias = Annotated[
    StatusGetSessionsStatisticsAggregationResponse | str,
    open_enum_validator(StatusGetSessionsStatisticsAggregationResponse),
]
