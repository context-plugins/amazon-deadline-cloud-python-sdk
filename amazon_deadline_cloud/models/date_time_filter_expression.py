from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.operator import OperatorOrStr


class DateTimeFilterExpression(SdkBaseModel):
    name: str
    """The name of the date-time field to filter on."""

    operator: OperatorOrStr
    """The type of comparison to use to filter the results."""

    date_time: RFC3339DateTime = Field(alias="dateTime")
    """The date and time."""


class DateTimeFilterExpressionDict(TypedDict):
    name: str
    operator: OperatorOrStr
    date_time: RFC3339DateTime
