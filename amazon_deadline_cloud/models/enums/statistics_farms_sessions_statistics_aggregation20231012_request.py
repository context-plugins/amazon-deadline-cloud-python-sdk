from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticsFarmsSessionsStatisticsAggregation20231012Request(str, Enum):
    SUM = "SUM"
    MIN = "MIN"
    MAX = "MAX"
    AVG = "AVG"

    __str__ = str.__str__


StatisticsFarmsSessionsStatisticsAggregation20231012RequestOrStr: TypeAlias = Annotated[
    StatisticsFarmsSessionsStatisticsAggregation20231012Request | str,
    open_enum_validator(StatisticsFarmsSessionsStatisticsAggregation20231012Request),
]
