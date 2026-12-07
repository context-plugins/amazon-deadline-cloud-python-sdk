from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sort_order_parameter_sort_expression import SortOrderParameterSortExpressionOrStr


class ParameterSortExpression(SdkBaseModel):
    sort_order: SortOrderParameterSortExpressionOrStr = Field(alias="sortOrder")
    """The sort order for the parameter."""

    name: str
    """The parameter name to sort by."""


class ParameterSortExpressionDict(TypedDict):
    sort_order: SortOrderParameterSortExpressionOrStr
    name: str
