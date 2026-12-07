from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The identifier of the resource that couldn't be found."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that couldn't be found."""

    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    context: NotRequired[dict[str, str]]
