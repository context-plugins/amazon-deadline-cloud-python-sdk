from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorSearchGroupedFilterExpressions(str, Enum):
    """The operators to include in the search."""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


OperatorSearchGroupedFilterExpressionsOrStr: TypeAlias = Annotated[
    OperatorSearchGroupedFilterExpressions | str, open_enum_validator(OperatorSearchGroupedFilterExpressions)
]
