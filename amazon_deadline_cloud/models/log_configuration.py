from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogConfiguration(SdkBaseModel):
    log_driver: str = Field(alias="logDriver")
    """The log drivers for worker related logs."""

    options: Optional[dict[str, str]] = UNSET
    """The options for a log driver."""

    parameters: Optional[dict[str, str]] = UNSET
    """The parameters for the log configuration."""

    error: Optional[str] = UNSET
    """The log configuration error details."""


class LogConfigurationDict(TypedDict):
    log_driver: str
    options: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    error: NotRequired[str]
