from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_step_consumer import StatusStepConsumerOrStr


class StepConsumer(SdkBaseModel):
    step_id: str = Field(alias="stepId")
    """The step ID."""

    status: StatusStepConsumerOrStr
    """The step consumer status."""


class StepConsumerDict(TypedDict):
    step_id: str
    status: StatusStepConsumerOrStr
