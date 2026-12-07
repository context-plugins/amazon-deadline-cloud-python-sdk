from __future__ import annotations

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator_search_grouped_filter_expressions import OperatorSearchGroupedFilterExpressionsOrStr

if TYPE_CHECKING:
    from .search_filter_expression import SearchFilterExpression, SearchFilterExpressionDict


class SearchGroupedFilterExpressions(SdkBaseModel):
    filters: list[SearchFilterExpression]
    """The filters to use for the search."""

    operator: OperatorSearchGroupedFilterExpressionsOrStr
    """The operators to include in the search."""


class SearchGroupedFilterExpressionsDict(TypedDict):
    filters: list[SearchFilterExpressionDict]
    operator: OperatorSearchGroupedFilterExpressionsOrStr
