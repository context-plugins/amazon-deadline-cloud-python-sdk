from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_filter_expression import DateTimeFilterExpression, DateTimeFilterExpressionDict
from .parameter_filter_expression import ParameterFilterExpression, ParameterFilterExpressionDict
from .search_grouped_filter_expressions import SearchGroupedFilterExpressions, SearchGroupedFilterExpressionsDict
from .search_term_filter_expression import SearchTermFilterExpression, SearchTermFilterExpressionDict
from .string_filter_expression import StringFilterExpression, StringFilterExpressionDict
from .string_list_filter_expression import StringListFilterExpression, StringListFilterExpressionDict


class SearchFilterExpression(SdkBaseModel):
    """Exactly one member is set."""

    date_time_filter: Optional[DateTimeFilterExpression] = Field(default=UNSET, alias="dateTimeFilter")
    parameter_filter: Optional[ParameterFilterExpression] = Field(default=UNSET, alias="parameterFilter")
    search_term_filter: Optional[SearchTermFilterExpression] = Field(default=UNSET, alias="searchTermFilter")
    string_filter: Optional[StringFilterExpression] = Field(default=UNSET, alias="stringFilter")
    string_list_filter: Optional[StringListFilterExpression] = Field(default=UNSET, alias="stringListFilter")
    group_filter: Optional[SearchGroupedFilterExpressions] = Field(default=UNSET, alias="groupFilter")


class SearchFilterExpressionDict(TypedDict):
    date_time_filter: NotRequired[DateTimeFilterExpressionDict]
    parameter_filter: NotRequired[ParameterFilterExpressionDict]
    search_term_filter: NotRequired[SearchTermFilterExpressionDict]
    string_filter: NotRequired[StringFilterExpressionDict]
    string_list_filter: NotRequired[StringListFilterExpressionDict]
    group_filter: NotRequired[SearchGroupedFilterExpressionsDict]
