from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class FarmsQueuesJobsJobIdTemplate20231012Request(SdkBaseModel):
    target_s3_location: S3Location = Field(alias="targetS3Location")


class FarmsQueuesJobsJobIdTemplate20231012RequestDict(TypedDict):
    target_s3_location: S3LocationDict
