from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobDetailsJobAttachmentSettings(SdkBaseModel):
    s3_bucket_name: str = Field(alias="s3BucketName")
    """The Amazon S3 bucket name."""

    root_prefix: str = Field(alias="rootPrefix")
    """The root prefix."""


class JobDetailsJobAttachmentSettingsDict(TypedDict):
    s3_bucket_name: str
    root_prefix: str
