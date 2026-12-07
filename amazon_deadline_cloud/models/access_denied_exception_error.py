from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedExceptionError(SdkBaseModel):
    message: str
    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class AccessDeniedExceptionErrorDict(TypedDict):
    message: str
    context: NotRequired[dict[str, str]]
