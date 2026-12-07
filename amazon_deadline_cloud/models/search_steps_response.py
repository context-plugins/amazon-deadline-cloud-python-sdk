from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step_search_summary import StepSearchSummary, StepSearchSummaryDict


class SearchStepsResponse(SdkBaseModel):
    steps: list[StepSearchSummary]
    """The steps in the search."""

    next_item_offset: Optional[int] = Field(default=UNSET, alias="nextItemOffset")
    """The next item offset for the search results."""

    total_results: int = Field(alias="totalResults")
    """The total number of results in the search."""


class SearchStepsResponseDict(TypedDict):
    steps: list[StepSearchSummaryDict]
    next_item_offset: NotRequired[int]
    total_results: int
