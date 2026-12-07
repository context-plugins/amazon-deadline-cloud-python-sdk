from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WindowsUser(SdkBaseModel):
    user: str
    """The user."""

    password_arn: str = Field(alias="passwordArn")
    """The password ARN for the Windows user."""


class WindowsUserDict(TypedDict):
    user: str
    password_arn: str
