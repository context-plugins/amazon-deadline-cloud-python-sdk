from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator_parameter_filter_expression import OperatorParameterFilterExpressionOrStr


class ParameterFilterExpression(SdkBaseModel):
    name: str
    """The name of the parameter to filter on."""

    operator: OperatorParameterFilterExpressionOrStr
    """The type of comparison to use to filter results."""

    value: str
    """The parameter's value."""


class ParameterFilterExpressionDict(TypedDict):
    name: str
    operator: OperatorParameterFilterExpressionOrStr
    value: str
