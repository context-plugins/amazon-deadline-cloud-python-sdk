from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.template_type_aws_deadline_cloud_operations_api import TemplateTypeAwsDeadlineCloudOperationsApiOrStr


class CopyJobTemplateResponse(SdkBaseModel):
    template_type: TemplateTypeAwsDeadlineCloudOperationsApiOrStr = Field(alias="templateType")
    """The format of the job template, either JSON or YAML."""


class CopyJobTemplateResponseDict(TypedDict):
    template_type: TemplateTypeAwsDeadlineCloudOperationsApiOrStr
