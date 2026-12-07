from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLimitResponse(SdkBaseModel):
    limit_id: str = Field(alias="limitId")
    """A unique identifier for the limit. Use this identifier in other operations, such as CreateQueueLimitAssociation
    and DeleteLimit."""


class CreateLimitResponseDict(TypedDict):
    limit_id: str
