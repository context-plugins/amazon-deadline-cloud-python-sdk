from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sort_order import SortOrderOrStr


class FieldSortExpression(SdkBaseModel):
    sort_order: SortOrderOrStr = Field(alias="sortOrder")
    """The sort order for the field."""

    name: str
    """The name of the field."""


class FieldSortExpressionDict(TypedDict):
    sort_order: SortOrderOrStr
    name: str
