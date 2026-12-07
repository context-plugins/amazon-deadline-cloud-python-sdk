from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Location(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the Amazon S3 bucket."""

    key: str
    """The Amazon S3 object key that uniquely identifies the Amazon S3 bucket."""


class S3LocationDict(TypedDict):
    bucket_name: str
    key: str
