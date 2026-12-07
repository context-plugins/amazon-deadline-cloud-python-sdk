from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator_variant_apptjq import OperatorVariantApptjqOrStr


class StringListFilterExpression(SdkBaseModel):
    name: str
    """The field name to search."""

    operator: OperatorVariantApptjqOrStr
    """The type of comparison to use for this search."""

    values: list[str]
    """The list of string values to search for."""


class StringListFilterExpressionDict(TypedDict):
    name: str
    operator: OperatorVariantApptjqOrStr
    values: list[str]
