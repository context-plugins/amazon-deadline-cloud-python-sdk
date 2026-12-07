from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator_variant_apptjq import OperatorVariantApptjqOrStr


class StringFilterExpression(SdkBaseModel):
    name: str
    """The field name to search."""

    operator: OperatorVariantApptjqOrStr
    """The type of comparison to use for this search."""

    value: str
    """The string to search for."""


class StringFilterExpressionDict(TypedDict):
    name: str
    operator: OperatorVariantApptjqOrStr
    value: str
