from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserJobsFirst(SdkBaseModel):
    user_identity_id: str = Field(alias="userIdentityId")
    """The user's ID."""


class UserJobsFirstDict(TypedDict):
    user_identity_id: str
