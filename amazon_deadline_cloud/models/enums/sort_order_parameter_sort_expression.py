from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderParameterSortExpression(str, Enum):
    """The sort order for the parameter."""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderParameterSortExpressionOrStr: TypeAlias = Annotated[
    SortOrderParameterSortExpression | str, open_enum_validator(SortOrderParameterSortExpression)
]
