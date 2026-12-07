from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class AwsCredentials(SdkBaseModel):
    access_key_id: str = Field(alias="accessKeyId")
    """The IAM access key ID."""

    secret_access_key: str = Field(alias="secretAccessKey")
    """The IAM secret access key."""

    session_token: str = Field(alias="sessionToken")
    """The IAM session token"""

    expiration: RFC3339DateTime
    """The expiration date and time of the IAM credentials."""


class AwsCredentialsDict(TypedDict):
    access_key_id: str
    secret_access_key: str
    session_token: str
    expiration: RFC3339DateTime
