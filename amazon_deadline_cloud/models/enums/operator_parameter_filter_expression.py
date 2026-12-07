from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorParameterFilterExpression(str, Enum):
    """The type of comparison to use to filter results."""

    EQUAL = "EQUAL"
    NOT_EQUAL = "NOT_EQUAL"
    GREATER_THAN_EQUAL_TO = "GREATER_THAN_EQUAL_TO"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN_EQUAL_TO = "LESS_THAN_EQUAL_TO"
    LESS_THAN = "LESS_THAN"
    ANY_EQUALS = "ANY_EQUALS"
    ALL_NOT_EQUALS = "ALL_NOT_EQUALS"

    __str__ = str.__str__


OperatorParameterFilterExpressionOrStr: TypeAlias = Annotated[
    OperatorParameterFilterExpression | str, open_enum_validator(OperatorParameterFilterExpression)
]
