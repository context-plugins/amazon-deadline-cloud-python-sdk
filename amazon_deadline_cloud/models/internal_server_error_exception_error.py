from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerErrorExceptionError(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds a client should wait before retrying the request."""


class InternalServerErrorExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
