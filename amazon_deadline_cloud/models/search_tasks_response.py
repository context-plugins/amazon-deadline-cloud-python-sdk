from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_search_summary import TaskSearchSummary, TaskSearchSummaryDict


class SearchTasksResponse(SdkBaseModel):
    tasks: list[TaskSearchSummary]
    """Tasks in the search."""

    next_item_offset: Optional[int] = Field(default=UNSET, alias="nextItemOffset")
    """The next item offset for the search results."""

    total_results: int = Field(alias="totalResults")
    """The total number of results in the search."""


class SearchTasksResponseDict(TypedDict):
    tasks: list[TaskSearchSummaryDict]
    next_item_offset: NotRequired[int]
    total_results: int
