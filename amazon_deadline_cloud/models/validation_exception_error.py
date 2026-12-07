from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_unknownoperation import ReasonUnknownoperationOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: ReasonUnknownoperationOrStr
    """The reason that the request failed validation."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of fields that failed validation."""

    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonUnknownoperationOrStr
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
    context: NotRequired[dict[str, str]]
