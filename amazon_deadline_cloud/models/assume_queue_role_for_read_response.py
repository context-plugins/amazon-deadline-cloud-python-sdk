from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict


class AssumeQueueRoleForReadResponse(SdkBaseModel):
    credentials: AwsCredentials


class AssumeQueueRoleForReadResponseDict(TypedDict):
    credentials: AwsCredentialsDict
