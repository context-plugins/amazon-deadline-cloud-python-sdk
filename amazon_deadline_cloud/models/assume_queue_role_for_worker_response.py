from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict


class AssumeQueueRoleForWorkerResponse(SdkBaseModel):
    credentials: Optional[AwsCredentials] = UNSET


class AssumeQueueRoleForWorkerResponseDict(TypedDict):
    credentials: NotRequired[AwsCredentialsDict]
