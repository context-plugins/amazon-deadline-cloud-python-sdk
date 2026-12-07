from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MeteredProductSummary(SdkBaseModel):
    product_id: str = Field(alias="productId")
    """The product ID."""

    family: str
    """The family to which the metered product belongs."""

    vendor: str
    """The vendor."""

    port: int
    """The port on which the metered product should run."""


class MeteredProductSummaryDict(TypedDict):
    product_id: str
    family: str
    vendor: str
    port: int
