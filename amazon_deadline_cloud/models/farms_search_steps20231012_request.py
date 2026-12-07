from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_grouped_filter_expressions import SearchGroupedFilterExpressions, SearchGroupedFilterExpressionsDict
from .search_sort_expression import SearchSortExpression, SearchSortExpressionDict


class FarmsSearchSteps20231012Request(SdkBaseModel):
    filter_expressions: Optional[SearchGroupedFilterExpressions] = Field(default=UNSET, alias="filterExpressions")
    sort_expressions: Optional[list[SearchSortExpression]] = Field(default=UNSET, alias="sortExpressions")
    """The search terms for a resource."""

    item_offset: int = Field(alias="itemOffset")
    """The offset for the search results."""

    page_size: Optional[int] = Field(default=UNSET, alias="pageSize")
    """Specifies the number of results to return."""

    queue_ids: list[str] = Field(alias="queueIds")
    """The queue IDs in the step search."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID to use in the step search."""


class FarmsSearchSteps20231012RequestDict(TypedDict):
    filter_expressions: NotRequired[SearchGroupedFilterExpressionsDict]
    sort_expressions: NotRequired[list[SearchSortExpressionDict]]
    item_offset: int
    page_size: NotRequired[int]
    queue_ids: list[str]
    job_id: NotRequired[str]
