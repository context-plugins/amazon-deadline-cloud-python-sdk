from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type import MatchTypeOrStr


class SearchTermFilterExpression(SdkBaseModel):
    search_term: str = Field(alias="searchTerm")
    """The term to search for."""

    match_type: Optional[MatchTypeOrStr] = Field(default=UNSET, alias="matchType")
    """Specifies how Deadline Cloud matches your search term in the results. If you don't specify a matchType the
    default is FUZZY_MATCH. FUZZY_MATCH - Matches if a portion of the search term is found in the result. CONTAINS -
    Matches if the exact search term is contained in the result."""


class SearchTermFilterExpressionDict(TypedDict):
    search_term: str
    match_type: NotRequired[MatchTypeOrStr]
