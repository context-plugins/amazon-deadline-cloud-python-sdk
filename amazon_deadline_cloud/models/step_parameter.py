from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_deadline_cloud_operations_api import TypeAwsDeadlineCloudOperationsApiOrStr
from .step_parameter_chunks import StepParameterChunks, StepParameterChunksDict


class StepParameter(SdkBaseModel):
    name: str
    """The name of the parameter."""

    type_: TypeAwsDeadlineCloudOperationsApiOrStr = Field(alias="type")
    """The data type of the parameter."""

    chunks: Optional[StepParameterChunks] = UNSET


class StepParameterDict(TypedDict):
    name: str
    type_: TypeAwsDeadlineCloudOperationsApiOrStr
    chunks: NotRequired[StepParameterChunksDict]
