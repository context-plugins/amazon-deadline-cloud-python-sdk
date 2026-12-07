from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict


class AssumeFleetRoleForReadResponse(SdkBaseModel):
    credentials: AwsCredentials


class AssumeFleetRoleForReadResponseDict(TypedDict):
    credentials: AwsCredentialsDict
