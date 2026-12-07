from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConsumedUsages(SdkBaseModel):
    approximate_dollar_usage: float = Field(alias="approximateDollarUsage")
    """The amount of the budget consumed."""


class ConsumedUsagesDict(TypedDict):
    approximate_dollar_usage: float
